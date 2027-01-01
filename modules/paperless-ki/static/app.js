'use strict';
const $ = id => document.getElementById(id);
const themeToggle = $('theme-toggle');
function updateThemeButton(){const dark=document.documentElement.dataset.theme!=='light';themeToggle.textContent=dark?'☀ Hellmodus':'☾ Dunkelmodus';themeToggle.setAttribute('aria-label',dark?'Zum Hellmodus wechseln':'Zum Dunkelmodus wechseln');}
themeToggle.addEventListener('click',()=>{const theme=document.documentElement.dataset.theme==='light'?'dark':'light';document.documentElement.dataset.theme=theme;try{localStorage.setItem('paperless-ki-theme',theme)}catch{}updateThemeButton();});
updateThemeButton();
const state = { preview: null, edits: [], job: null, busy: false };
function notice(message, ok=false) { const el=$('alert'); el.textContent=message; el.className='notice'+(ok?' ok':''); el.hidden=false; }
function csrf() { const c=document.cookie.split('; ').find(x=>x.startsWith('csrftoken=')); return c ? decodeURIComponent(c.slice('csrftoken='.length)) : ''; }
async function api(path, body) {
  const options={credentials:'same-origin',headers:{}};
  if(body!==undefined){ options.method='POST';options.headers['Content-Type']='application/json';options.headers['X-CSRFToken']=csrf();options.body=JSON.stringify(body); }
  const response=await fetch('/ki/api/'+path,options); let data;
  try { data=await response.json(); } catch { throw Error('Serverantwort nicht lesbar'); }
  if(!response.ok) throw Error(data.error||'Anfrage fehlgeschlagen');return data;
}
function el(tag, text, cls){const n=document.createElement(tag);if(text!==undefined)n.textContent=text;if(cls)n.className=cls;return n;}
function option(value,text,selected=false){const n=el('option',text);n.value=value;n.selected=selected;return n;}
function field(label,input,hint){const wrap=el('label',label);wrap.append(input);if(hint)wrap.append(el('small',hint));return wrap;}
function byId(items,id){return items.find(x=>x.id===id)?.name || (id==null?'–':`ID ${id}`);}
function tagNames(catalog, ids){return ids.map(id=>byId(catalog.tags,id)).join(', ') || '–';}
function setTab(which){for(const name of ['analysis','import','years']){$(name).hidden=which!==name;$('tab-'+name).classList.toggle('active',which===name);}$('alert').hidden=true;}
$('tab-analysis').addEventListener('click',()=>setTab('analysis'));
$('tab-import').addEventListener('click',()=>setTab('import'));
$('tab-years').addEventListener('click',()=>setTab('years'));
$('analysis-form').addEventListener('submit',async e=>{
 e.preventDefault();if(state.busy)return;
 const mode=$('mode').value;
 if(mode==='initial'&&!confirm('Erstanalyse: Alle eigenen Dokumente werden unabhängig vom KI-Status analysiert. Fortfahren?'))return;
 try { const r=await api('analyze',{mode,model:$('model').value,max_pages:Number($('pages').value),context:Number($('context').value),document_id:$('document-id').value?Number($('document-id').value):null});state.job=r.job;sessionStorage.setItem('paperless-ki-job',r.job);state.busy=true;$('start').disabled=true;$('progress').hidden=false;poll(); }
 catch(err){notice(err.message);}
});
async function poll(){
 if(!state.job)return;
 try{const j=await api('jobs/'+state.job);$('progress').hidden=false;const completed=j.done+j.skipped;$('progress-title').textContent=j.state==='running'?'Analyse läuft':j.state==='done'?'Analyse abgeschlossen':'Analyse abgebrochen';$('progress-count').textContent=`${completed} / ${j.total} · ${j.done} abgeschlossen · ${j.saved||0} gespeichert · ${j.deferred||0} zurückgestellt · ${j.failed||0} fehlgeschlagen · Wachhalten: ${j.wake||'wird vorbereitet'}`; $('progress-bar').max=Math.max(j.total,1);$('progress-bar').value=completed;
 $('progress-detail').textContent=(j.current?`Dokument-ID ${j.current} wird verarbeitet. `:'')+(j.folder?`Ergebnisordner im Austausch: ${j.folder}`:'');
 const errors=$('errors');errors.replaceChildren();for(const x of j.errors||[])errors.append(el('li',`${x.id?'ID '+x.id+': ':''}${x.category?x.category+': ':''}${x.reason}`));
 $('cancel').hidden=j.state!=='running';$('cancel').disabled=!!j.cancel_requested;
 if(j.state==='running'){state.busy=true;$('start').disabled=true;setTimeout(poll,3000);}else{state.busy=false;$('start').disabled=false;sessionStorage.removeItem('paperless-ki-job');state.job=null;notice(j.state==='done'?`Analyse beendet: ${j.done} erfolgreich, ${j.skipped} zurückgestellt oder fehlgeschlagen.`:'Analyse abgebrochen. Bereits gespeicherte Ergebnisse prüfen.',j.state==='done');}}
 catch(err){state.busy=false;$('start').disabled=false;notice('Laufstatus nicht erreichbar: '+err.message+'. Bereits gespeicherte Ergebnisse bleiben im Austauschordner.');}
}
$('cancel').addEventListener('click',async()=>{if(!state.job)return;try{await api('jobs/'+state.job+'/cancel',{});$('cancel').disabled=true;notice('Anhalten angefordert. Die laufende Modellanfrage wird zunächst beendet; gespeicherte Ergebnisse bleiben erhalten.');}catch(err){notice(err.message);}});
$('file').addEventListener('change',async e=>{
 const file=e.target.files[0];if(!file)return;
 try{if(file.size>8*1024*1024)throw Error('Datei ist größer als 8 MiB');const data=JSON.parse(await file.text());state.preview=await api('preview',data);renderRecords();notice(`${state.preview.items.length} Dokumente geladen. Änderungen können vor dem Import bearbeitet werden.`,true);}
 catch(err){state.preview=null;$('records').replaceChildren();$('preview-actions').hidden=true;notice('Datei konnte nicht geladen werden: '+err.message);}
});
function renderRecords(){
 const root=$('records');root.replaceChildren();$('summary').hidden=true;state.edits=[];const c=state.preview.catalog;
 for(const row of state.preview.items){
  const p=row.proposal||{}, d=row.current;const card=el('article',undefined,'record');const head=el('div',undefined,'record-head');const check=document.createElement('input');check.type='checkbox';check.checked=true;check.setAttribute('aria-label',`Dokument ${row.id} auswählen`);const heading=el('div');heading.append(el('h3',`Dokument ${row.id} · ${d.title||'Ohne Titel'}`));const link=el('a','In Paperless öffnen');link.href=`/documents/${row.id}/details`;link.target='_blank';link.rel='noopener noreferrer';heading.append(link);head.append(check,heading);card.append(head);
  let issueChecked=null;if(Array.isArray(p.issues)&&p.issues.length){card.append(el('p',p.issues.join(' · '),'note'));const wrap=el('label',undefined,'issue-check');issueChecked=document.createElement('input');issueChecked.type='checkbox';wrap.append(issueChecked,document.createTextNode(' Unklarheiten geprüft'));card.append(wrap);}
  const grid=el('div',undefined,'grid');
  const title=document.createElement('input');title.value=typeof p.title==='string'?p.title:(d.title||'');title.maxLength=128;grid.append(field('Titel',title));
  const date=document.createElement('input');date.type='date';date.value=p.date||String(d.created||'').slice(0,10);date.readOnly=true;grid.append(field('Erkanntes Datum (nur Hinweis)',date,'Das gespeicherte Dokumentdatum wird nicht verändert.'));
  const typ=document.createElement('select');typ.append(option('','Bitte auswählen',!p.document_type));for(const x of c.types)typ.append(option(x.id,x.name,p.document_type===x.id));grid.append(field('Dokumenttyp',typ,'Nur vorhandene Dokumenttypen stehen zur Auswahl.'));
  const tags=document.createElement('select');tags.multiple=true;const proposed=Array.isArray(p.tags)?p.tags:[];for(const x of c.tags.filter(t=>t.name!=='Posteingang'&&!t.name.startsWith('System:')))tags.append(option(x.id,x.name,proposed.includes(x.id)));grid.append(field('Tags',tags,'Mehrfachauswahl: Strg-Taste beim Anklicken gedrückt halten.'));
  const corr=document.createElement('select');corr.append(option('','Aktuellen Korrespondenten beibehalten',!p.correspondent));for(const x of c.correspondents)corr.append(option(x.id,x.name,p.correspondent===x.id));grid.append(field('Vorhandener Korrespondent',corr));
  const fresh=document.createElement('input');fresh.maxLength=128;fresh.placeholder='Nur falls noch nicht vorhanden';fresh.value=p.new_correspondent||'';fresh.addEventListener('input',()=>{if(fresh.value.trim())corr.value='';});corr.addEventListener('change',()=>{if(corr.value)fresh.value='';});grid.append(field('Neuer Korrespondent',fresh,'Wird vor der Übernahme gesondert angezeigt.'));
  const originalCheck=document.createElement('input');originalCheck.type='checkbox';const originalLabel=el('label',undefined,'issue-check');originalLabel.append(originalCheck,document.createTextNode(' Original persönlich geprüft (erforderlich für „Original entbehrlich“; keine Vernichtungsfreigabe)'));card.append(grid,originalLabel);root.append(card);state.edits.push({row,check,title,date,typ,tags,corr,fresh,issueChecked,originalCheck});
 }
 $('preview-actions').hidden=state.edits.length===0;
}
function collect(){return state.edits.filter(x=>x.check.checked).map(x=>({id:x.row.id,title:x.title.value.trim(),date:x.date.value||null,document_type:x.typ.value?Number(x.typ.value):null,tags:[...x.tags.selectedOptions].map(o=>Number(o.value)),correspondent:x.corr.value?Number(x.corr.value):null,new_correspondent:x.fresh.value.trim(),original_reviewed:x.originalCheck.checked,expected_modified:x.row.current.modified}));}
$('review').addEventListener('click',()=>{
 if(state.edits.some(x=>x.check.checked&&x.issueChecked&&!x.issueChecked.checked)){notice('Bitte die gemeldeten Unklarheiten der ausgewählten Dokumente prüfen und bestätigen.');return;}
 const items=collect();if(!items.length){notice('Bitte mindestens ein Dokument auswählen.');return;}
 if(items.some(x=>!x.title||!x.document_type)){notice('Bitte für jedes ausgewählte Dokument einen Titel und einen vorhandenen Dokumenttyp auswählen.');return;}
  const originals=['Original aufbewahren','Original prüfen','Original entbehrlich'];const tagMap=new Map(state.preview.catalog.tags.map(t=>[t.id,t.name]));
  if(items.some(x=>x.tags.filter(id=>originals.includes(tagMap.get(id))).length!==1)){notice('Bitte für jedes Dokument genau einen Original-Tag auswählen.');return;}
  if(items.some(x=>x.tags.some(id=>tagMap.get(id)==='Original entbehrlich')&&!x.original_reviewed)){notice('Bitte die persönliche Prüfung für „Original entbehrlich“ bestätigen.');return;}
 state.confirmedItems=items;const target=$('summary-list');target.replaceChildren();const c=state.preview.catalog;
  for(const item of items){const old=state.preview.items.find(x=>x.id===item.id).current;const cor=item.new_correspondent?`NEU: ${item.new_correspondent}`:item.correspondent?byId(c.correspondents,item.correspondent):`${byId(c.correspondents,old.correspondent)} (beibehalten)`;const summary=`ID ${item.id}\nTitel: ${old.title||'–'} → ${item.title}\nDokumentdatum: ${String(old.created||'').slice(0,10)||'–'} (unverändert)\nTyp: ${byId(c.types,old.document_type)} → ${byId(c.types,item.document_type)}\nTags: ${tagNames(c,old.tags||[])} → ${tagNames(c,item.tags)} (System-Tags bleiben, Posteingang wird entfernt)\nKorrespondent: ${byId(c.correspondents,old.correspondent)} → ${cor}`;target.append(el('div',summary,'summary-row'));}
 $('summary').hidden=false;$('preview-actions').hidden=true;$('summary').scrollIntoView({behavior:'smooth'});
});
$('back-edit').addEventListener('click',()=>{$('summary').hidden=true;$('preview-actions').hidden=false;});
$('confirm-import').addEventListener('click',async()=>{
 const button=$('confirm-import');button.disabled=true;
  try{const result=await api('import',{items:state.confirmedItems});if(result.partial){notice(`Import gestoppt bei ID ${result.failed_id}: ${result.error}. Bereits übernommen: ${result.imported.join(', ')||'keine'}. Aktuelles Dokument und neue Korrespondenten prüfen; Datei erneut laden und bereits übernommene Dokumente ausschließen.`);$('summary').hidden=true;$('records').replaceChildren();$('preview-actions').hidden=true;$('file').value='';state.edits=[];}else{notice(`${result.imported.length} Dokumente übernommen und überprüft.`,true);$('summary').hidden=true;$('records').replaceChildren();$('preview-actions').hidden=true;state.edits=[];}}
 catch(err){notice('Importantwort fehlt: '+err.message+'. Bereits übernommene Dokumente prüfen; Datei erneut laden und diese ausschließen.');$('summary').hidden=true;$('records').replaceChildren();$('preview-actions').hidden=true;$('file').value='';state.edits=[];}finally{button.disabled=false;}
});
$('load-years').addEventListener('click',async()=>{
 try{const data=await api('year-preview',{});state.yearEdits=[];const root=$('year-records');root.replaceChildren();$('year-summary').hidden=true;
  for(const row of data.items){const d=row.current;const card=el('article',undefined,'record');const choose=document.createElement('input');choose.type='checkbox';choose.disabled=row.blocked;const head=el('label',`Dokument ${d.id} · ${d.title||'Ohne Titel'} `);head.prepend(choose);card.append(head);const link=el('a','In Paperless öffnen');link.href=`/documents/${d.id}/details`;link.target='_blank';link.rel='noopener noreferrer';card.append(link);
   card.append(el('p',`Gespeichertes Dokumentdatum: ${String(d.created||'').slice(0,10)||'unbekannt'} · nur ein Hinweis, Datum bleibt unverändert.`));
   if(row.blocked)card.append(el('p','Nicht sichtbare Tags: bitte direkt in Paperless prüfen.','note'));
   const year=document.createElement('select');year.append(option('','Jahr auswählen',!row.suggested_year));for(const y of data.years)year.append(option(y.id,y.name,row.suggested_year===y.id));card.append(field('Jahres-Tag',year,'Bestehende Zuordnungen bleiben vorausgewählt und werden nur durch deine bestätigte Auswahl verändert.'));
   const checked=document.createElement('input');checked.type='checkbox';const label=el('label',undefined,'issue-check');label.append(checked,document.createTextNode(' Ausstellungs- oder Absendedatum persönlich geprüft'));card.append(label);root.append(card);state.yearEdits.push({row,choose,year,checked});
  }
  $('review-years').hidden=!state.yearEdits.length;notice(`${data.items.length} eigene Dokumente geladen. Noch nichts wurde geändert.`,true);
 }catch(err){notice('Jahresvorschau nicht verfügbar: '+err.message);}
});
$('review-years').addEventListener('click',()=>{
 const chosen=state.yearEdits.filter(x=>x.choose.checked);if(!chosen.length){notice('Bitte mindestens ein Dokument auswählen.');return;}
 if(chosen.some(x=>!x.year.value||!x.checked.checked)){notice('Bitte für jedes ausgewählte Dokument ein Jahr wählen und die persönliche Prüfung bestätigen.');return;}
 state.yearItems=chosen.map(x=>({id:x.row.current.id,year_tag:Number(x.year.value),expected_modified:x.row.current.modified,reviewed:true}));
 const list=$('year-summary-list');list.replaceChildren();for(const x of chosen)list.append(el('p',`ID ${x.row.current.id}: ${x.year.options[x.year.selectedIndex].textContent} · Dokumentdatum und Posteingang bleiben unverändert.`));
 $('year-summary').hidden=false;$('year-summary').scrollIntoView({behavior:'smooth'});
});
$('confirm-years').addEventListener('click',async()=>{const button=$('confirm-years');button.disabled=true;try{const result=await api('year-import',{items:state.yearItems});if(result.partial)notice(`Jahreszuordnung bei ID ${result.failed_id} angehalten. Bereits übernommen: ${result.imported.length}. Das aktuelle Dokument bitte prüfen.`);else{notice(`${result.imported.length} Jahres-Tags übernommen und geprüft.`,true);$('year-summary').hidden=true;$('year-records').replaceChildren();$('review-years').hidden=true;}}catch(err){notice('Jahreszuordnung fehlgeschlagen: '+err.message);}finally{button.disabled=false;}});
 (async()=>{try{const u=await api('me');$('account').textContent=`${u.username} · Paperless-Konto`;$('model').value=u.model;$('mode').querySelector('option[value="initial"]').disabled=!u.initial_enabled;const previous=sessionStorage.getItem('paperless-ki-job');if(previous){state.job=previous;poll();}}catch(e){$('account').textContent='Nicht angemeldet';notice('Bitte zuerst im selben Browser bei Paperless anmelden: '+e.message);$('start').disabled=true;}})();

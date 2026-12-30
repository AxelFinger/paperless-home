import sys, pathlib, unittest, tempfile, copy
from unittest.mock import patch
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]))
import core, app

CAT={'tags':[{'id':3,'name':'Posteingang'},{'id':4,'name':'Immobilie'},{'id':5,'name':'Wasser'},{'id':6,'name':'System: KI ausstehend'},{'id':7,'name':'System: Manuelle Prüfung'},{'id':20,'name':'Original aufbewahren'},{'id':21,'name':'Original prüfen'},{'id':22,'name':'Original entbehrlich'},{'id':30,'name':'2022'},{'id':31,'name':'2021'}], 'types':[{'id':9,'name':'Gebührenbescheid'}], 'correspondents':[{'id':12,'name':'Gemeinde'}]}
DOC={'id':1,'owner':10,'title':'Alt','created':'2021-01-01','document_type':9,'correspondent':12,'tags':[3,4,7,999], 'modified':'2026-01-01T10:00:00Z','page_count':2,'content':'Wassergebühren'}
EDIT={'id':1,'title':'Wasser','date':'2021-02-01','document_type':9,'correspondent':12,'new_correspondent':'','tags':[5,21],'expected_modified':DOC['modified']}
class Fake:
 def __init__(self):self.doc=copy.deepcopy(DOC);self.cat=copy.deepcopy(CAT);self.calls=[]
 def catalog(self):return copy.deepcopy(self.cat)
 def detail(self,id):assert id==1;return copy.deepcopy(self.doc)
 def list(self,kind,filters=None):
  if kind=='documents':return [copy.deepcopy(self.doc)]
  raise AssertionError(kind)
 def call(self,path,method='GET',payload=None):
  self.calls.append((path,method,copy.deepcopy(payload)))
  if path=='/api/correspondents/':
   row={'id':14, **payload};self.cat['correspondents'].append(row);return row
  if method=='PATCH':self.doc.update(payload);self.doc['modified']='2026-01-01T10:01:00Z';return copy.deepcopy(self.doc)
  raise AssertionError(path)

class Tests(unittest.TestCase):
 def setUp(self):
  self.wake=patch('app.WakeGuard'); self.wake.start(); self.addCleanup(self.wake.stop)
 def test_model_only_existing(self):
  p=core.model_result({'title':'Wasser','date':'2021-02-01','document_type':'Gebührenbescheid','tags':['Wasser','Unsinn'],'correspondent':'Neue Gemeinde'},CAT['tags'],CAT['types'],CAT['correspondents'])
  self.assertEqual(p['tags'],[5]);self.assertEqual(p['document_type'],9);self.assertEqual(p['new_correspondent'],'Neue Gemeinde');self.assertTrue(p['issues'])
 def test_ambiguous_metadata_is_not_automatically_selected_or_created(self):
  tags=copy.deepcopy(CAT['tags'])+[{'id':99,'name':'2021'},{'id':98,'name':'Wasser'}]
  corr=copy.deepcopy(CAT['correspondents'])+[{'id':97,'name':'Gemeinde'}]
  p=core.model_result({'title':'Test','date':'2021-02-01','document_type':'Gebührenbescheid','tags':['Wasser'],'correspondent':'Gemeinde'},tags,CAT['types'],corr,'01.02.2021',[])
  self.assertNotIn(5,p['tags']);self.assertNotIn(98,p['tags']);self.assertNotIn(31,p['tags']);self.assertNotIn(99,p['tags'])
  self.assertIsNone(p['correspondent']);self.assertEqual(p['new_correspondent'],'');self.assertGreaterEqual(len(p['issues']),3)
 def test_year_suggestion_requires_unambiguous_evidenced_date(self):
  raw={'title':'Wasser','date':'2022-01-02','document_type':'Gebührenbescheid','tags':['Wasser','Original prüfen'],'correspondent':'Gemeinde'}
  p=core.model_result(raw,CAT['tags'],CAT['types'],CAT['correspondents'],'Datum 02.01.2022',[])
  self.assertIn(30,p['tags']);self.assertIn(21,p['tags']);self.assertTrue(p['issues'])
  p=core.model_result(raw,CAT['tags'],CAT['types'],CAT['correspondents'],'02.01.2022 und 03.04.2021',[])
  self.assertNotIn(30,p['tags'])
  p=core.model_result(raw,CAT['tags'],CAT['types'],CAT['correspondents'],'02.01.2022',[30,22])
  self.assertIn(30,p['tags']);self.assertIn(22,p['tags']);self.assertNotIn(21,p['tags'])
 def test_green_original_needs_manual_confirmation(self):
  with self.assertRaises(core.Problem):core.validate_item(DOC,{**EDIT,'tags':[22]},CAT,10)
  p=core.validate_item(DOC,{**EDIT,'tags':[22],'original_reviewed':True},CAT,10)
  self.assertIn(22,p['tags']);self.assertNotIn('created',p)
 def test_year_preview_preserves_existing_and_never_uses_model(self):
  f=Fake();f.doc['tags']=[3,4,30]
  with patch.object(app,'request_json') as model:
   p=app.year_preview(f,10);self.assertEqual(p['items'][0]['suggested_year'],30)
   edit={'id':1,'year_tag':31,'reviewed':True,'expected_modified':f.doc['modified']}
   result=app.import_years(f,10,[edit]);self.assertEqual(result['imported'],[1]);self.assertEqual(f.doc['tags'],[3,4,31]);self.assertEqual(f.doc['created'],DOC['created']);model.assert_not_called()
 def test_year_import_requires_review_and_refuses_hidden_tags(self):
  f=Fake();edit={'id':1,'year_tag':31,'reviewed':False,'expected_modified':f.doc['modified']}
  with self.assertRaises(core.Problem):app.import_years(f,10,[edit])
  edit['reviewed']=True
  with self.assertRaises(core.Problem):app.import_years(f,10,[edit])
  self.assertEqual(f.calls,[])
 def test_import_preserves_unknown_and_technical_tags(self):
  p=core.validate_item(DOC,EDIT,CAT,10);self.assertEqual(p['tags'],[3,5,7,21,999]);self.assertNotIn('created',p)
 def test_fails_closed(self):
  for key,val in [('tags',[9999]),('document_type',888),('expected_modified','stale')]:
   edit={**EDIT,key:val}
   with self.assertRaises(core.Problem):core.validate_item(DOC,edit,CAT,10)
  with self.assertRaises(core.Problem):core.validate_item(DOC,EDIT,CAT,11)
 def test_import_no_model_and_only_doc_patch(self):
  f=Fake();result=app.do_import(f,10,[copy.deepcopy(EDIT)]);self.assertEqual(result['imported'],[1]);self.assertEqual([x[0] for x in f.calls],['/api/documents/1/','/api/documents/1/']);self.assertEqual(f.doc['tags'],[5,7,21,999]);self.assertIn(3,f.calls[0][2]['tags']);self.assertNotIn('content',f.calls[0][2]);self.assertNotIn('created',f.calls[0][2])
 def test_metadata_failure_keeps_inbox(self):
  f=Fake()
  with patch.object(f,'call',side_effect=core.Problem('Fehler')):
   result=app.do_import(f,10,[copy.deepcopy(EDIT)])
  self.assertTrue(result['partial']);self.assertTrue(result['current_may_be_changed']);self.assertIn(3,f.doc['tags'])
 def test_inbox_failure_reports_partial_and_keeps_inbox(self):
  f=Fake(); original=f.call; calls=[0]
  def fail_second(*args,**kwargs):
   calls[0]+=1
   if calls[0]==2: raise core.Problem('Fehler')
   return original(*args,**kwargs)
  with patch.object(f,'call',side_effect=fail_second):result=app.do_import(f,10,[copy.deepcopy(EDIT)])
  self.assertTrue(result['partial']);self.assertTrue(result['current_may_be_changed']);self.assertIn(3,f.doc['tags'])
 def test_preflight_invalid_no_writes(self):
  f=Fake()
  with self.assertRaises(core.Problem):app.do_import(f,10,[{**EDIT,'tags':[1000]}])
  self.assertEqual(f.calls,[])
 def test_new_correspondent_only_after_import(self):
  f=Fake();r=app.do_import(f,10,[{**EDIT,'correspondent':None,'new_correspondent':'Neue Gemeinde'}]);self.assertEqual(r['imported'],[1]);self.assertEqual(f.doc['correspondent'],14);self.assertEqual([x[0] for x in f.calls],['/api/correspondents/','/api/documents/1/','/api/documents/1/'])
 def test_pending_analysis_saves_before_status_removal(self):
  f=Fake();f.doc['tags']=[3,6];j={'id':'abcd','user':10,'state':'running','done':0,'skipped':0,'total':0,'current':None,'errors':[]}
  answer={'done':True,'done_reason':'stop','prompt_eval_count':100,'response':'{"title":"Wasser","date":"2021-02-01","document_type":"Gebührenbescheid","tags":["Wasser"],"correspondent":"Gemeinde"}'}
  with tempfile.TemporaryDirectory() as d,patch.object(app,'OUT',pathlib.Path(d)),patch.object(app,'request_json',return_value=answer) as ollama:
   app.run_job(j,'pending',10,40960,'qwen3:8b',f);self.assertEqual(j['done'],1);self.assertEqual(ollama.call_count,1);self.assertEqual(f.doc['tags'],[3]);self.assertTrue(list(pathlib.Path(d).rglob('ergebnisse.json')))
 def test_wake_loss_after_model_saves_without_removing_pending(self):
  f=Fake();f.doc['tags']=[3,6];j={'id':'abcd','user':10,'state':'running','done':0,'skipped':0,'total':0,'current':None,'errors':[]}
  answer={'done':True,'done_reason':'stop','prompt_eval_count':100,'response':'{"title":"Wasser","date":null,"document_type":"Gebührenbescheid","tags":["Wasser"],"correspondent":"Gemeinde"}'}
  app.WakeGuard.return_value.ensure.side_effect=[None,None,app.WakeError('Wachhalten verloren')]
  with tempfile.TemporaryDirectory() as d,patch.object(app,'OUT',pathlib.Path(d)),patch.object(app,'request_json',return_value=answer):
   app.run_job(j,'pending',10,40960,'qwen3:8b',f)
   self.assertEqual(j['state'],'error');self.assertEqual(j['saved'],1);self.assertIn(6,f.doc['tags']);self.assertTrue(list(pathlib.Path(d).rglob('ergebnisse.json')))
 def test_wake_loss_during_invalid_answer_cannot_be_reported_as_done(self):
  f=Fake();f.doc['tags']=[3,6];j={'id':'abcd','user':10,'state':'running','done':0,'skipped':0,'total':0,'current':None,'errors':[]}
  answer={'done':True,'done_reason':'stop','prompt_eval_count':100,'response':'{"title":"","tags":[]}'}
  app.WakeGuard.return_value.ensure.side_effect=[None,None,app.WakeError('Wachhalten verloren')]
  with tempfile.TemporaryDirectory() as d,patch.object(app,'OUT',pathlib.Path(d)),patch.object(app,'request_json',return_value=answer):
   app.run_job(j,'pending',10,40960,'qwen3:8b',f);self.assertEqual(j['state'],'error');self.assertIn(6,f.doc['tags']);self.assertEqual(j['failed'],1)
 def test_cancel_before_model_preserves_pending(self):
  f=Fake();f.doc['tags']=[3,6];j={'id':'abcd','user':10,'state':'running','done':0,'skipped':0,'total':0,'current':None,'errors':[],'cancel_requested':True}
  with tempfile.TemporaryDirectory() as d,patch.object(app,'OUT',pathlib.Path(d)),patch.object(app,'request_json') as ollama:
   app.run_job(j,'pending',10,40960,'qwen3:8b',f);self.assertEqual(j['state'],'error');self.assertIn(6,f.doc['tags']);ollama.assert_not_called()
 def test_selected_id_never_processes_other_pending_documents(self):
  f=Fake();f.doc['tags']=[3,6];j={'id':'abcd','user':10,'state':'running','done':0,'skipped':0,'total':0,'current':None,'errors':[],'only_id':2}
  with tempfile.TemporaryDirectory() as d,patch.object(app,'OUT',pathlib.Path(d)),patch.object(app,'request_json') as ollama:
   app.run_job(j,'pending',10,40960,'qwen3:8b',f);self.assertEqual(j['state'],'error');self.assertIn(6,f.doc['tags']);ollama.assert_not_called()
 def test_model_connection_failure_stops_without_changing_status(self):
  f=Fake();f.doc['tags']=[3,6];j={'id':'abcd','user':10,'state':'running','done':0,'skipped':0,'total':0,'current':None,'errors':[]}
  with tempfile.TemporaryDirectory() as d,patch.object(app,'OUT',pathlib.Path(d)),patch.object(app,'request_json',side_effect=core.Problem('Verbindung fehlgeschlagen')):
   app.run_job(j,'pending',10,40960,'qwen3:8b',f);self.assertEqual(j['state'],'error');self.assertIn(6,f.doc['tags']);self.assertEqual(f.calls,[])
 def test_existing_result_is_deferred_without_model_or_status_write(self):
  f=Fake();f.doc['tags']=[3,6];j={'id':'abcd','user':10,'state':'running','done':0,'skipped':0,'total':0,'current':None,'errors':[]}
  with tempfile.TemporaryDirectory() as d,patch.object(app,'OUT',pathlib.Path(d)),patch.object(app,'request_json') as ollama:
   old=pathlib.Path(d)/'10'/'old'/'ergebnisse.json';old.parent.mkdir(parents=True)
   old.write_text(__import__('json').dumps({'schema':'paperless-ki/1','owner':10,'items':[{'id':1,'owner':10}]}))
   before=old.read_bytes();app.run_job(j,'pending',10,40960,'qwen3:8b',f)
   self.assertEqual(j['deferred'],1);self.assertIn(6,f.doc['tags']);self.assertEqual(f.calls,[]);self.assertEqual(old.read_bytes(),before);ollama.assert_not_called()
 def test_cloud_model_and_public_endpoint_rejected(self):
  with self.assertRaises(core.Problem):app.add_job({'id':10},'pending',10,40960,'example:cloud',Fake())
  with tempfile.TemporaryDirectory() as d,patch.object(app,'PAPERLESS','http://127.0.0.1:8000'),patch.object(app,'ORIGIN','https://example.test'),patch.object(app,'OLLAMA','https://8.8.8.8:11434'),patch.object(app,'ALLOWED',{10}),patch.object(app,'OUT',pathlib.Path(d)):
   with self.assertRaises(core.Problem):app.check_config()
 def test_status_failure_keeps_result_and_stops(self):
  f=Fake();f.doc['tags']=[3,6];j={'id':'abcd','user':10,'state':'running','done':0,'skipped':0,'total':0,'current':None,'errors':[]}
  answer={'done':True,'done_reason':'stop','prompt_eval_count':100,'response':'{"title":"Wasser","date":null,"document_type":"Gebührenbescheid","tags":["Wasser"],"correspondent":"Gemeinde"}'}
  with tempfile.TemporaryDirectory() as d,patch.object(app,'OUT',pathlib.Path(d)),patch.object(app,'request_json',return_value=answer) as ollama,patch.object(f,'call',side_effect=core.Problem('Netzwerk')):
   app.run_job(j,'pending',10,40960,'qwen3:8b',f);self.assertEqual(j['state'],'error');self.assertEqual(ollama.call_count,1);self.assertTrue(list(pathlib.Path(d).rglob('ergebnisse.json')));self.assertIn('Status-Tag ist noch vorhanden',j['errors'][0]['reason'])
 def test_status_http_error_after_commit_saves_current_baseline_and_stops(self):
  f=Fake();f.doc['tags']=[3,6];j={'id':'abcd','user':10,'state':'running','done':0,'skipped':0,'total':0,'current':None,'errors':[]}
  answer={'done':True,'done_reason':'stop','prompt_eval_count':100,'response':'{"title":"Wasser","date":null,"document_type":"Gebührenbescheid","tags":["Wasser"],"correspondent":"Gemeinde"}'}
  original=f.call
  def committed_then_fails(*args,**kwargs):
   original(*args,**kwargs)
   raise core.Problem('HTTP 500 bei /api/documents/1/; bitte Rechte und Server prüfen')
  with tempfile.TemporaryDirectory() as d,patch.object(app,'OUT',pathlib.Path(d)),patch.object(app,'request_json',return_value=answer),patch.object(f,'call',side_effect=committed_then_fails):
   app.run_job(j,'pending',10,40960,'qwen3:8b',f)
   result=__import__('json').loads(next(pathlib.Path(d).rglob('ergebnisse.json')).read_text(encoding='utf-8'))
   log=__import__('json').loads(next(pathlib.Path(d).rglob('protokoll.json')).read_text(encoding='utf-8'))
   self.assertEqual(j['state'],'error');self.assertEqual(j['saved'],1);self.assertEqual(j['done'],0)
   self.assertEqual(result['items'][0]['baseline']['modified'],f.doc['modified']);self.assertNotIn(6,f.doc['tags'])
   self.assertEqual(log['failure']['status'],'entfernt');self.assertEqual(log['failure']['http_status'],500)
   self.assertIn('HTTP 500',j['errors'][0]['reason']);self.assertNotIn('/api/',str(log))
 def test_status_http_error_does_not_hide_unrelated_changes(self):
  f=Fake();f.doc['tags']=[3,6];j={'id':'abcd','user':10,'state':'running','done':0,'skipped':0,'total':0,'current':None,'errors':[]}
  answer={'done':True,'done_reason':'stop','prompt_eval_count':100,'response':'{"title":"Wasser","date":null,"document_type":"Gebührenbescheid","tags":["Wasser"],"correspondent":"Gemeinde"}'}
  original=f.call
  def changes_then_fails(*args,**kwargs):
   original(*args,**kwargs);f.doc['title']='Andere Änderung'
   raise core.Problem('HTTP 500 bei /api/documents/1/')
  with tempfile.TemporaryDirectory() as d,patch.object(app,'OUT',pathlib.Path(d)),patch.object(app,'request_json',return_value=answer),patch.object(f,'call',side_effect=changes_then_fails):
   app.run_job(j,'pending',10,40960,'qwen3:8b',f)
   result=__import__('json').loads(next(pathlib.Path(d).rglob('ergebnisse.json')).read_text(encoding='utf-8'))
   self.assertEqual(result['items'][0]['baseline']['modified'],DOC['modified'])
   self.assertEqual(j['failure']['baseline'],'erneut_pruefen')
 def test_preview_flags_changed_document(self):
  f=Fake();data={'schema':'paperless-ki/1','owner':10,'items':[{'id':1,'owner':10,'baseline':{'modified':'old'},'proposal':{'issues':[]}}]}
  result=app.make_preview(f,10,data);self.assertIn('seit der Analyse geändert',result['items'][0]['proposal']['issues'][0])
 def test_failed_or_long_not_untagged(self):
  for changes in ({'page_count':11},{'content':''}):
   f=Fake();f.doc.update(changes);f.doc['tags']=[3,6];j={'id':'abc','user':10,'state':'running','done':0,'skipped':0,'total':0,'current':None,'errors':[]}
   with tempfile.TemporaryDirectory() as d,patch.object(app,'OUT',pathlib.Path(d)),patch.object(app,'request_json') as ollama:
    app.run_job(j,'pending',10,40960,'qwen3:8b',f);self.assertEqual(j['skipped'],1);self.assertEqual(j['deferred'],1);self.assertEqual(f.doc['tags'],[3,6]);ollama.assert_not_called()
if __name__=='__main__':unittest.main()

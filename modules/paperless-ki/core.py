"""Deterministic validation and projection for Paperless KI."""
from __future__ import annotations
import copy
import re
from datetime import date

PENDING = 'System: KI ausstehend'
INBOX = 'Posteingang'
SPECIAL_PREFIX = 'System:'
ORIGINALS = ('Original aufbewahren', 'Original prüfen', 'Original entbehrlich')
YEAR = re.compile(r'^(?:19|20)\d{2}$')

class Problem(Exception):
    pass

def need(ok, message):
    if not ok:
        raise Problem(message)

def unique_by_name(items, name):
    result = [x for x in items if x.get('name', '').casefold() == name.casefold()]
    need(len(result) <= 1, 'Mehrdeutiger Name: ' + name)
    return result[0] if result else None

def by_id(items):
    return {x['id']: x for x in items}

def proposal_match(items, name, issues, label):
    """Never choose between same-named visible objects automatically."""
    matches=[x for x in items if x.get('name','').casefold()==name.casefold()]
    if len(matches)>1:
        issues.append(label+' ist mehrfach vorhanden; manuell auswählen')
        return None, True
    return (matches[0] if matches else None), False

def year_from_ocr(value, content):
    """Return a year only for one unambiguous numeric date matching the proposal."""
    if not value or not isinstance(content, str): return None
    try: proposed=date.fromisoformat(value)
    except (ValueError,TypeError): return None
    dates=set()
    if re.search(r'(?i)\b\d{1,2}\.?\s+(?:januar|februar|märz|april|mai|juni|juli|august|september|oktober|november|dezember)\s+\d{4}\b',content): return None
    for m in re.finditer(r'(?<!\d)(?:(\d{4})-(\d{1,2})-(\d{1,2})|(\d{1,2})[./-](\d{1,2})[./-](\d{4}))(?!\d)',content):
        try:
            parts=m.groups(); dates.add(date(int(parts[0]),int(parts[1]),int(parts[2])) if parts[0] else date(int(parts[5]),int(parts[4]),int(parts[3])))
        except ValueError: continue
    return str(proposed.year) if dates=={proposed} else None

def model_result(raw, tags, types, correspondents, content='', current_tags=()):
    """All categories are mapped solely to pre-existing visible IDs."""
    need(isinstance(raw, dict), 'KI-Antwort ist kein JSON-Objekt')
    title = raw.get('title')
    need(isinstance(title, str) and 0 < len(title.strip()) <= 128, 'KI-Titel ungültig')
    raw_tags = raw.get('tags')
    need(isinstance(raw_tags, list) and all(isinstance(t, str) for t in raw_tags), 'KI-Tags ungültig')
    need(len(raw_tags) <= 3, 'Mehr als drei KI-Tags')
    available_tags = [t for t in tags if t['name'] != INBOX and not t['name'].startswith(SPECIAL_PREFIX) and not YEAR.fullmatch(t['name']) and t['name'] != ORIGINALS[2]]
    chosen = []; matched = []
    issues = []
    for tag in raw_tags:
        hit, ambiguous = proposal_match(available_tags, tag.strip(), issues, 'Tag')
        if hit and hit['id'] not in chosen:
            chosen.append(hit['id']); matched.append(hit['id'])
        elif not hit and not ambiguous:
            issues.append('Unbekannter Tag: ' + tag[:128])
    dtype = raw.get('document_type')
    need(dtype is None or isinstance(dtype, str), 'Dokumenttyp ungültig')
    hit, type_ambiguous = proposal_match(types, dtype.strip(), issues, 'Dokumenttyp') if dtype else (None,False)
    if dtype and not hit and not type_ambiguous:
        issues.append('Unbekannter Dokumenttyp: ' + dtype[:128])
    if not dtype:
        issues.append('Dokumenttyp nicht erkannt')
    corr = raw.get('correspondent')
    need(corr is None or isinstance(corr, str), 'Korrespondent ungültig')
    corr = corr.strip() if corr else ''
    need(len(corr) <= 128, 'Korrespondent zu lang')
    corr_hit, corr_ambiguous = proposal_match(correspondents, corr, issues, 'Korrespondent') if corr else (None,False)
    created = raw.get('date')
    if created:
        try: date.fromisoformat(created)
        except (ValueError, TypeError):
            issues.append('Datum ungültig'); created = None
    existing=[t for t in tags if t['id'] in current_tags]
    existing_year=[t for t in existing if YEAR.fullmatch(t['name'])]
    existing_original=[t for t in existing if t['name'] in ORIGINALS]
    # Existing manual year/original selections always take precedence.
    chosen=[i for i in chosen if by_id(tags)[i]['name'] not in ORIGINALS]
    if existing_original:
        chosen.extend(t['id'] for t in existing_original if t['id'] not in chosen)
    else:
        proposed_ids=matched
        suggested=[t for t in available_tags if t['name'] in ORIGINALS[:2] and t['id'] in proposed_ids]
        if len(suggested)==1: chosen.append(suggested[0]['id'])
        elif len(suggested)>1: issues.append('Mehrere Original-Tags vorgeschlagen')
    if existing_year:
        chosen.extend(t['id'] for t in existing_year if t['id'] not in chosen)
    else:
        year=year_from_ocr(created,content)
        if year:
            tag, year_ambiguous=proposal_match(tags,year,issues,'Jahres-Tag')
            if tag: chosen.append(tag['id']); issues.append('Ausstellungsdatum und Jahres-Tag manuell prüfen')
            elif not year_ambiguous: issues.append('Passender Jahres-Tag nicht vorhanden')
        else: issues.append('Ausstellungsjahr nicht eindeutig')
    return {'title': title.strip(), 'date': created, 'document_type': hit['id'] if hit else None,
            'tags': chosen, 'correspondent': corr_hit['id'] if corr_hit else None,
            'new_correspondent': corr if corr and not corr_hit and not corr_ambiguous else '', 'issues': issues}

def validate_item(doc, edited, catalog, owner):
    need(doc.get('owner') == owner and doc.get('id') == edited.get('id'), 'Fremdes oder ungültiges Dokument')
    title = edited.get('title')
    need(isinstance(title, str) and 0 < len(title.strip()) <= 128, 'Ungültiger Titel')
    dtype = edited.get('document_type')
    need(type(dtype) is int and dtype in by_id(catalog['types']), 'Vorhandenen Dokumenttyp auswählen')
    tag_ids = edited.get('tags')
    available_tags = {x['id'] for x in catalog['tags'] if x['name'] != INBOX and not x['name'].startswith(SPECIAL_PREFIX)}
    need(isinstance(tag_ids,list) and all(type(x) is int and x in available_tags for x in tag_ids) and len(set(tag_ids)) == len(tag_ids), 'Nur vorhandene allgemeine Tags auswählen')
    all_tags = by_id(catalog['tags'])
    original_tags=[t for t in catalog['tags'] if t['name'] in ORIGINALS]
    need(len(original_tags)==3 and {t['name'] for t in original_tags}==set(ORIGINALS),'Vereinbarte Original-Tags sind nicht eindeutig verfügbar')
    selected_original=[all_tags[i]['name'] for i in tag_ids if all_tags[i]['name'] in ORIGINALS]
    need(len(selected_original)==1,'Genau einen Original-Tag auswählen')
    need(selected_original[0]!=ORIGINALS[2] or edited.get('original_reviewed') is True,'Original entbehrlich benötigt eine bestätigte manuelle Prüfung')
    need(sum(bool(YEAR.fullmatch(all_tags[i]['name'])) for i in tag_ids)<=1,'Höchstens einen Jahres-Tag auswählen')
    corr = edited.get('correspondent')
    new = edited.get('new_correspondent', '')
    need(isinstance(new,str) and len(new.strip()) <= 128, 'Ungültiger Korrespondent')
    need((corr is None or (type(corr) is int and corr in by_id(catalog['correspondents']))) and not (corr and new.strip()), 'Korrespondent eindeutig auswählen')
    if new.strip():
        hit = unique_by_name(catalog['correspondents'], new.strip())
        need(hit is None, 'Korrespondent existiert bereits: ' + new.strip())
    chosen_date = edited.get('date')
    if chosen_date:
        try: date.fromisoformat(chosen_date)
        except (TypeError, ValueError): raise Problem('Datum ungültig')
    elif chosen_date is not None and chosen_date != '':
        raise Problem('Datum ungültig')
    expected_modified = edited.get('expected_modified')
    need(isinstance(expected_modified,str) and expected_modified == doc.get('modified'), 'Dokument wurde seit der Vorschau geändert')
    inbox = unique_by_name(catalog['tags'], INBOX)
    need(inbox is not None, 'Posteingang-Tag ist nicht sichtbar')
    # Keep inbox until the metadata update is verified; remove it in a second step.
    preserve = {i for i in doc.get('tags', []) if i == inbox['id'] or i not in all_tags or all_tags[i]['name'].startswith(SPECIAL_PREFIX)}
    result_tags = sorted(set(tag_ids) | preserve)
    payload = {'title': title.strip(), 'document_type': dtype, 'tags': result_tags}
    # The Paperless document date must never be changed by this import.
    if corr is not None: payload['correspondent'] = corr
    elif new.strip(): pass
    # An empty correspondent retains the original rather than silently deleting it.
    return payload

def safe_baseline(doc):
    return {k:copy.deepcopy(doc.get(k)) for k in ('id','owner','title','created','document_type','correspondent','tags','modified')}

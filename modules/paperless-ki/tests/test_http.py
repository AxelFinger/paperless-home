import json,sys,pathlib,threading,unittest,urllib.request,urllib.error,copy,time,tempfile
from unittest.mock import patch
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]))
import app
from test_core import CAT,DOC

class Mock(BaseHTTPRequestHandler):
 state={}
 def log_message(self,*a):pass
 def respond(self,v):
  b=json.dumps(v).encode();self.send_response(200);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
 def do_GET(self):
  s=self.state;path=self.path.split('?')[0]
  if path=='/api/ui_settings/': return self.respond({'user':{'id':11 if 'zweites-konto' in self.headers.get('Cookie','') else 10,'username':'test','is_superuser':False,'is_staff':False}})
  if path=='/api/documents/1/':return self.respond(s['doc'])
  kind=path.strip('/').split('/')[-1];items={'documents':[s['doc']],'tags':CAT['tags'],'document_types':CAT['types'],'correspondents':CAT['correspondents']}.get(kind)
  if items is not None:return self.respond({'count':len(items),'next':None,'results':items})
  self.send_error(404)
 def do_PATCH(self):
  n=int(self.headers['Content-Length']);p=json.loads(self.rfile.read(n));self.state['patches'].append((self.path,p));self.state['doc'].update(p);self.state['doc']['modified']='later';return self.respond(self.state['doc'])
 def do_POST(self):
  if self.path=='/api/generate':
   self.state['ollama']+=1
   return self.respond({'done':True,'done_reason':'stop','prompt_eval_count':10,'response':json.dumps({'title':'Wasser','date':'2021-01-01','document_type':'Gebührenbescheid','tags':['Wasser','Original prüfen'],'correspondent':'Gemeinde'})})
  self.send_error(404)

class HTTPTest(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.wake=patch('app.WakeGuard');cls.wake.start()
  cls.local=patch.dict(app.os.environ,{'OLLAMA_LOCAL_VERIFIED':'1'});cls.local.start()
  cls.tmp=tempfile.TemporaryDirectory();app.OUT=pathlib.Path(cls.tmp.name);app.ORIGIN='https://example.test';app.ALLOWED={10};Mock.state={'doc':copy.deepcopy(DOC),'patches':[],'ollama':0};Mock.state['doc']['tags']=[3,6]
  cls.mock=ThreadingHTTPServer(('127.0.0.1',0),Mock);threading.Thread(target=cls.mock.serve_forever,daemon=True).start();app.PAPERLESS=f'http://127.0.0.1:{cls.mock.server_port}';app.OLLAMA=app.PAPERLESS
  cls.server=ThreadingHTTPServer(('127.0.0.1',0),app.Handler);threading.Thread(target=cls.server.serve_forever,daemon=True).start();cls.base=f'http://127.0.0.1:{cls.server.server_port}'
 @classmethod
 def tearDownClass(cls):cls.mock.shutdown();cls.server.shutdown();cls.tmp.cleanup();cls.local.stop();cls.wake.stop()
 def send(self,path,body=None,cookie='sessionid=pilot; csrftoken=test',origin='https://example.test',csrf='test'):
  data=None if body is None else json.dumps(body).encode();h={'Cookie':cookie,'Origin':origin,'X-CSRFToken':csrf,'Content-Type':'application/json'}
  try:
   with urllib.request.urlopen(urllib.request.Request(self.base+path,data=data,headers=h),timeout=4) as r:return r.status,json.load(r)
  except urllib.error.HTTPError as e:return e.code,json.load(e)
 def test_end_to_end_and_owner_guard(self):
  code,v=self.send('/ki/api/me');self.assertEqual((code,v['id']),(200,10))
  code,v=self.send('/ki/api/me',cookie='sessionid=zweites-konto');self.assertEqual(code,400)
  code,v=self.send('/ki/api/analyze',{'mode':'pending','max_pages':10,'context':40960,'model':'qwen3:8b'},origin='https://evil.test');self.assertEqual(code,400);self.assertEqual(Mock.state['ollama'],0)
  code,v=self.send('/ki/api/analyze',{'mode':'pending','max_pages':10,'context':40960,'model':'qwen3:8b'},csrf='falsch');self.assertEqual(code,400);self.assertEqual(Mock.state['ollama'],0)
  code,v=self.send('/ki/api/analyze',{'mode':'initial','max_pages':10,'context':40960,'model':'qwen3:8b'});self.assertEqual(code,400);self.assertEqual(Mock.state['ollama'],0)
  code,v=self.send('/ki/api/analyze',{'mode':'pending','max_pages':10,'context':40960,'model':'qwen3:8b'});self.assertEqual(code,200)
  for _ in range(100):
   _,j=self.send('/ki/api/jobs/'+v['job'])
   if j['state']!='running':break
   time.sleep(.02)
  self.assertEqual(j['state'],'done',j);self.assertEqual(j['done'],1,j);self.assertEqual(Mock.state['doc']['tags'],[3]);self.assertEqual(Mock.state['ollama'],1)
  f=list(pathlib.Path(self.tmp.name).rglob('ergebnisse.json'))[0];data=json.loads(f.read_text());code,preview=self.send('/ki/api/preview',data);self.assertEqual(code,200,preview)
  row=preview['items'][0];p=row['proposal'];edit={'id':row['id'],'title':p['title'],'date':p['date'],'document_type':p['document_type'],'tags':p['tags'],'correspondent':p['correspondent'],'new_correspondent':'','expected_modified':row['current']['modified']}
  code,r=self.send('/ki/api/import',{'items':[edit]});self.assertEqual(code,200,r);self.assertEqual(r['imported'],[1]);self.assertEqual(Mock.state['ollama'],1);self.assertEqual(Mock.state['doc']['tags'],[5,21])
 def test_cancel_requires_session_owner_and_csrf(self):
  app.jobs['synthetic']={'id':'synthetic','user':10,'state':'running'}
  try:
   code,_=self.send('/ki/api/jobs/synthetic/cancel',{},csrf='falsch');self.assertEqual(code,400)
   self.assertNotIn('cancel_requested',app.jobs['synthetic'])
   code,_=self.send('/ki/api/jobs/synthetic/cancel',{},cookie='sessionid=zweites-konto; csrftoken=test');self.assertEqual(code,400)
   code,result=self.send('/ki/api/jobs/synthetic/cancel',{});self.assertEqual(code,200);self.assertTrue(result['cancel_requested'])
  finally:app.jobs.pop('synthetic',None)
if __name__=='__main__':unittest.main()

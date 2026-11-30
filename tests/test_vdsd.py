import hashlib, json, os, subprocess, sys, tempfile, time, unittest
from pathlib import Path
REPO=Path(__file__).resolve().parents[1]
class VDSDTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)/'app'; self.root.mkdir()
        self.v=self.root/'.claude/vdsd'; self.d=self.root/'docs/vdsd'
        self.env=dict(os.environ, XDG_STATE_HOME=str(Path(self.tmp.name)/'state'), PYTHONDONTWRITEBYTECODE='1')
    def cmd(self,*args,check=True,input=None):
        return subprocess.run(args,cwd=self.root,env=self.env,text=True,input=input,capture_output=True,check=check)
    def install(self,*args,check=True): return self.cmd(sys.executable,str(REPO/'install.py'),str(self.root),*args,check=check)
    def runscript(self,script,*args,**kw): return self.cmd(sys.executable,str(self.v/script),*args,**kw)
    def approval(self):
        # Simulated approved snapshot for hook tests, never used in real projects.
        paths=[self.d/n for n in ('SCOPE.md','PLAN.md','REQUIREMENTS.md','REVIEW.md')]+sorted((self.d/'ideas').glob('*/captures/*.md'))
        (self.v/'approval.json').write_text(json.dumps({'schema':1,'digest':{str(p.relative_to(self.d)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}}))
    def guard(self,tool,path=None):
        r=self.runscript('guard.py',input=json.dumps({'tool_name':tool,'cwd':str(self.root),'tool_input':{'file_path':str(path)} if path else {}})); return bool(r.stdout.strip())
    def arm_fixture(self,limit=2):
        self.approval(); state={'active':True,'session':None,'approval_sha':hashlib.sha256((self.v/'approval.json').read_bytes()).hexdigest(),'expires_at':time.time()+600,'max_continuations':limit,'continuations':0,'checkpoint_sha':hashlib.sha256((self.d/'CHECKPOINT.md').read_bytes()).hexdigest(),'reason':'fixture'}
        (self.v/'auto-continue-state.json').write_text(json.dumps(state))
    def hook(self,marker='VDSD_AUTO_CONTINUE',sid='one',event='Stop'):
        return self.runscript('auto_continue.py','hook',input=json.dumps({'hook_event_name':event,'session_id':sid,'last_assistant_message':marker})).stdout
    def test_install_and_repeat(self):
        (self.root/'CLAUDE.md').write_text('Custom guidance\n'); (self.root/'.claude').mkdir(); settings=self.root/'.claude/settings.json'; settings.write_text(json.dumps({'permissions':{'deny':['Bash(rm *)']},'hooks':{'Stop':[{'hooks':[{'type':'command','command':'echo custom'}]}]}}))
        self.install('--check'); self.assertFalse(self.v.exists()); self.install(); old=settings.read_text(); self.install(); self.assertEqual(old,settings.read_text()); self.assertIn('Custom guidance',(self.root/'CLAUDE.md').read_text()); self.assertEqual(json.loads(old)['permissions'],{'deny':['Bash(rm *)']}); self.assertEqual(len(list((self.root/'.claude/skills').glob('*/SKILL.md'))),57); self.assertEqual(self.runscript('control.py','status').stdout.strip(),'LOCKED')
    def test_conflict_and_preserve_docs(self):
        self.install(); (self.d/'STATE.md').write_text('Existing state'); self.install(); self.assertEqual((self.d/'STATE.md').read_text(),'Existing state'); f=self.root/'.claude/skills/capture/SKILL.md'; f.write_text('custom'); self.assertNotEqual(self.install(check=False).returncode,0); self.assertEqual(f.read_text(),'custom')
    def test_locked_guard_and_approval(self):
        self.install(); self.assertFalse(self.guard('Read')); self.assertTrue(self.guard('Bash')); self.assertTrue(self.guard('Write',self.root/'app.py')); self.assertFalse(self.guard('Write',self.d/'NOTES.md')); self.approval(); self.assertFalse(self.guard('Edit',self.root/'app.py')); self.assertTrue(self.guard('Edit',self.d/'PLAN.md')); (self.d/'PLAN.md').write_text('changed'); self.assertTrue(self.guard('Write',self.root/'app.py'))
    def test_no_noninteractive_approval(self):
        self.install(); self.assertNotEqual(self.runscript('control.py','approve',input='APPROVE\n',check=False).returncode,0); self.assertFalse((self.v/'approval.json').exists())
    def test_raw_capture(self):
        self.install(); folder=self.d/'ideas/IDEA-001/captures'; folder.mkdir(parents=True); self.approval(); self.runscript('raw_capture.py','IDEA-001',input='Original\n'); self.assertEqual(next(folder.glob('*.md')).read_text(),'Original\n'); self.assertFalse((self.v/'approval.json').exists())
    def test_inventory(self):
        self.install(); self.cmd('git','init','-q'); f=self.root/'app.py'; f.write_text('a'); self.cmd('git','add','app.py'); self.runscript('inventory.py'); data=self.d/'baseline/inventory.json'; self.assertEqual(json.loads(data.read_text())['changed'],['app.py']); self.runscript('inventory.py'); self.assertEqual(json.loads(data.read_text())['changed'],[]); f.write_text('b'); self.runscript('inventory.py'); self.assertEqual(json.loads(data.read_text())['changed'],['app.py'])
    def test_continuation_limit_and_session(self):
        self.install(); self.arm_fixture(1); cp=self.d/'CHECKPOINT.md'; cp.write_text('progress 1'); self.assertEqual(json.loads(self.hook())['decision'],'block'); cp.write_text('progress 2'); self.assertEqual(self.hook(sid='other'),''); self.assertEqual(self.hook(),''); state=json.loads((self.v/'auto-continue-state.json').read_text()); self.assertFalse(state['active']); self.assertIn('limit',state['reason'])
    def test_unchanged_checkpoint_and_revoked_approval(self):
        self.install(); self.arm_fixture(); self.assertEqual(self.hook(),''); self.assertFalse(json.loads((self.v/'auto-continue-state.json').read_text())['active']); self.arm_fixture(); (self.d/'PLAN.md').write_text('new scope'); (self.d/'CHECKPOINT.md').write_text('progress'); self.assertEqual(self.hook(),''); self.assertFalse(json.loads((self.v/'auto-continue-state.json').read_text())['active'])
    def test_stop_and_completion(self):
        self.install(); self.arm_fixture(); self.assertEqual(self.hook('VDSD_AUTO_DONE'),''); self.assertFalse(json.loads((self.v/'auto-continue-state.json').read_text())['active']); self.arm_fixture(); self.runscript('auto_continue.py','stop'); self.assertEqual(self.hook(),'')
    def test_metadata_only_event(self):
        self.install(); self.runscript('event.py',input=json.dumps({'hook_event_name':'PostToolUse','tool_name':'Read','tool_input':{'secret':'not stored'}})); log=Path(self.env['XDG_STATE_HOME'])/'vdsd/events.jsonl'; self.assertNotIn('not stored',log.read_text())
if __name__=='__main__': unittest.main()

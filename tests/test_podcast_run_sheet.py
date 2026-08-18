import importlib.util,unittest
from pathlib import Path
s=importlib.util.spec_from_file_location('x',Path(__file__).parents[1]/'src/podcast_run_sheet.py');x=importlib.util.module_from_spec(s);s.loader.exec_module(x)
class T(unittest.TestCase):
 def test_domain_workflow(self):
  r=x.run([{'title':'A','seconds':30},{'title':'B','seconds':10}],'2026-08-18',7); self.assertTrue(r['total_seconds']==40 and r['timeline'][1]['start_seconds']==30)
if __name__=='__main__':unittest.main()

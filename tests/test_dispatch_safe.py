import pathlib, subprocess, sys, tempfile, unittest
SCRIPT=pathlib.Path(__file__).parents[1]/'skills/dispatch-safe/scripts/dispatch_safe.py'
class DispatchSafeTest(unittest.TestCase):
 def test_help(self):
  r=subprocess.run([sys.executable,str(SCRIPT),'--help'],capture_output=True,text=True)
  self.assertEqual(r.returncode,0)
  self.assertIn('new',r.stdout)
if __name__=='__main__': unittest.main()

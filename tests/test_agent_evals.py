import json,pathlib,unittest
P=pathlib.Path(__file__).parents[1]/'evals/agent-evals.jsonl'
class AgentEvalsTest(unittest.TestCase):
 def test_rows(self):
  rows=[json.loads(x) for x in P.read_text().splitlines() if x.strip()]
  self.assertGreaterEqual(len(rows),10)
  for r in rows:
   self.assertTrue({'id','category','prompt','expected','fail_if'} <= r.keys())
   self.assertTrue(r['fail_if'])
if __name__=='__main__': unittest.main()

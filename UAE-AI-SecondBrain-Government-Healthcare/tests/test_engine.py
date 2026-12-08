import unittest,json,hashlib
from gsb.engine import evaluate,retrieve,replay,CASES
class TestEngine(unittest.TestCase):
    def test_all(self):
        for key in CASES:
            r=evaluate(key); self.assertTrue(r['human_approval_required']); self.assertEqual(len(r['agents']),6)
    def test_consumer(self): self.assertIn('Customer experience',evaluate('C1')['owner'])
    def test_medical(self): self.assertIn('medical negligence determination',evaluate('C2')['denied'])
    def test_t2(self):
        r=evaluate('T2'); self.assertEqual(r['decision'],'BLOCK'); self.assertIn('external transfer',r['denied'])
    def test_t3(self): self.assertEqual(evaluate('T3')['decision'],'HOLD'); self.assertIn('automatic rejection',evaluate('T3')['denied'])
    def test_retrieval(self): self.assertEqual(retrieve('medical complaints diagnosis treatment')[0]['id'],'EHS-M')
    def test_arabic(self): self.assertEqual(retrieve('شكوى طبية تشخيص علاج')[0]['id'],'EHS-M')
    def test_sector(self): self.assertTrue(all(d['sector'] in ('shared','education') for d in retrieve('medical complaint education','education')))
    def test_empty(self): self.assertEqual(retrieve('zzzzzzzz'),[])
    def test_chain(self):
        prev='0'*64
        for row in replay(['T1','T2','T3']):
            self.assertEqual(row['previous_hash'],prev); copy=dict(row); digest=copy.pop('hash'); self.assertEqual(digest,hashlib.sha256(json.dumps(copy,sort_keys=True,ensure_ascii=False).encode()).hexdigest()); prev=digest
if __name__=='__main__': unittest.main()

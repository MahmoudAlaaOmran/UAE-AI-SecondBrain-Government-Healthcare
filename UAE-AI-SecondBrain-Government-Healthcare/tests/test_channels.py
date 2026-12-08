import unittest
from unittest.mock import patch
from gsb.channels import catalog,governance,intelligence
from gsb import v3
class ChannelsTest(unittest.TestCase):
 def test_catalog(self):
  s=catalog()['sources'];self.assertEqual(len(s),17);self.assertEqual(len({x['id'] for x in s}),17);self.assertTrue(all('not connected' in x['status'] for x in s))
 def test_correlation(self):
  a=intelligence();self.assertEqual(a['raw_signals'],14);self.assertEqual(a['distinct_theme_correlations'],12)
 def test_governance(self):
  a=governance();self.assertEqual([x['article'] for x in a['articles']],list(range(1,12)));self.assertIsNone(a['effective_date'])
 def test_cumulative_model_bypass(self):
  prior=[{'case':v3.evaluate('T2')}]
  with patch('gsb.v3.bedrock',side_effect=AssertionError('unresolved privacy restriction')):
   a=v3.evaluate('T3',prior);self.assertEqual(a['decision'],'BLOCK');self.assertIn(6,a['governance_design_refs'])

 def test_feed(self):
  from gsb.channels import replay_feed
  self.assertEqual(replay_feed(0)['distinct'],0)
  self.assertEqual(replay_feed(14)['distinct'],12)
  self.assertEqual(sum(x['duplicate'] for x in replay_feed(14)['events']),2)
  with self.assertRaises(ValueError): replay_feed(15)

import unittest
from analysis import analyse
class Tests(unittest.TestCase):
 def test_shapes(self):
  r=analyse(); self.assertEqual(len(r['scores']),31); self.assertEqual(len(r['coefficients']),11); self.assertEqual(len(set(r['clusters'])),4)
 def test_metrics(self):
  r=analyse(); self.assertTrue(0<=sum(r['variance'])<=1); self.assertTrue(0<=r['r2']<=1); self.assertTrue(0<=r['anova_p']<=1); self.assertLessEqual(r['cpk'],r['cp'])
 def test_repeatable(self):
  self.assertEqual(analyse(),analyse())

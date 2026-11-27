import math,unittest
from retrieval import BM25,align,expand,quality,record_lines
class Tests(unittest.TestCase):
 def test_line_aligned_corpus_preserves_embedded_carriage_returns(self):
  self.assertEqual(record_lines(b'one\rinside\ntwo\n'),['one\rinside','two'])
 def test_bm25_ranking_and_missing_words(self):
  b=BM25({'a':'gold gold market','b':'apple fruit','c':'gold mining'});self.assertEqual(b.search({'gold':1})[0][0],'a');self.assertEqual(b.search({'unknown':1}),[]);self.assertEqual(b.search({'apple':1})[0][0],'b')
 def test_em_alignment_normalization_and_translation(self):
  table=align([('katze','cat'),('hund','dog'),('katze katze','cat cat')],5)
  self.assertAlmostEqual(sum(table['katze'].values()),1);self.assertIn('cat',expand('katze',table));self.assertEqual(expand('unseen',table),{'unseen':1})
 def test_graded_metric_hand_calculation(self):
  m=quality([('b',3),('a',2)],{'a':3,'b':1,'c':1});self.assertAlmostEqual(m['recall_at_10'],2/3)
  expected=(1+7/math.log2(3))/(7+1/math.log2(3)+1/math.log2(4));self.assertAlmostEqual(m['ndcg_at_10'],expected)
  with self.assertRaises(ValueError):quality([('a',1),('a',2)],{'a':1})

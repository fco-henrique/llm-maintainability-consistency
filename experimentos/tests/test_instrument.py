import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from run_experiment import parse
from analyze_results import ordinal_alpha
class TestInstrument(unittest.TestCase):
    def test_valid(self): self.assertEqual(parse('{"modularidade":1,"analisabilidade":5,"modificabilidade":3}')['modularidade'],1)
    def test_invalid(self):
        for s in ['{}','[]','{"modularidade":true,"analisabilidade":5,"modificabilidade":3}','{"modularidade":6,"analisabilidade":5,"modificabilidade":3}','{"modularidade":1,"modularidade":2,"analisabilidade":5,"modificabilidade":3}']:
            with self.subTest(s=s), self.assertRaises(ValueError):parse(s)
    def test_alpha(self):
        self.assertAlmostEqual(ordinal_alpha([[1,1,1],[5,5,5]]),1)
        self.assertIsNone(ordinal_alpha([[3,3,3],[3,3,3]]))
        self.assertLess(ordinal_alpha([[1,5],[1,5]]),0)
if __name__=='__main__': unittest.main()

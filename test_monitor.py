import unittest
from monitor import evaluate
def row(co2=500,h=45): return {"timestamp":"2026-01-01T00:00:00Z","temperature_c":22,"humidity_pct":h,"co2_ppm":co2}
class Tests(unittest.TestCase):
    def test_normal(self): self.assertEqual(evaluate(row())["warnings"],[])
    def test_threshold(self): self.assertEqual(len(evaluate(row(1000,75))["warnings"]),2)
    def test_invalid(self):
        with self.assertRaises(ValueError): evaluate(row(h=101))
        with self.assertRaises(ValueError): evaluate(row(co2=float("nan")))
if __name__=="__main__": unittest.main()

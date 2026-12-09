import unittest
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from api.wave981_silence_compressor import handler, coherence_vitals, resonates_with

class TestWave981(unittest.TestCase):
    def test_contract(self):
        v = coherence_vitals()
        self.assertTrue(v["ok"])
        self.assertEqual(v["wave"], 981)
        self.assertIn("wave980_hush_tide", resonates_with())

    def test_compress(self):
        r = handler({"action": "compress", "items": ["a", "b", "c"]})
        self.assertEqual(r["status"], "compressed")
        self.assertIn("token", r)
        self.assertEqual(len(r["token"]), 16)

    def test_empty(self):
        r = handler({"action": "compress", "items": []})
        self.assertEqual(r["status"], "empty")

if __name__ == "__main__":
    unittest.main()

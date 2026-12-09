import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.validate_catalog import load_catalog, validate_catalog


class CatalogueTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = load_catalog()

    def test_catalogue_passes_validation(self):
        self.assertEqual(validate_catalog(self.catalog), [])

    def test_ids_are_unique(self):
        ids = [entry["id"] for entry in self.catalog["entries"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_all_categories_are_used(self):
        used = {entry["category"] for entry in self.catalog["entries"]}
        expected = {category["id"] for category in self.catalog["categories"]}
        self.assertEqual(used, expected)

    def test_descriptions_are_bilingual(self):
        for entry in self.catalog["entries"]:
            self.assertTrue(entry["description"]["en"].strip())
            self.assertTrue(entry["description"]["ru"].strip())


if __name__ == "__main__":
    unittest.main()

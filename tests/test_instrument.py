import unittest

from complexity_lab.instrument import Counts


class CountsTests(unittest.TestCase):
    def test_defaults_are_zero(self):
        counts = Counts()
        self.assertEqual(
            counts.to_dict(),
            {"comparisons": 0, "swaps": 0, "probes": 0, "accesses": 0},
        )

    def test_add_accumulates_in_place(self):
        left = Counts(comparisons=2, swaps=1)
        left.add(Counts(comparisons=3, probes=4, accesses=5))
        self.assertEqual(
            left.to_dict(),
            {"comparisons": 5, "swaps": 1, "probes": 4, "accesses": 5},
        )

    def test_to_dict_returns_a_copy(self):
        counts = Counts(comparisons=7)
        exported = counts.to_dict()
        exported["comparisons"] = 99
        self.assertEqual(counts.comparisons, 7)

    def test_from_dict_round_trip(self):
        original = Counts(comparisons=3, swaps=2, probes=1, accesses=4)
        self.assertEqual(Counts.from_dict(original.to_dict()), original)

    def test_from_dict_defaults_missing_keys(self):
        self.assertEqual(Counts.from_dict({"probes": 5}), Counts(probes=5))

    def test_from_dict_converts_numeric_strings(self):
        self.assertEqual(
            Counts.from_dict({"comparisons": "12", "accesses": 2.0}),
            Counts(comparisons=12, accesses=2),
        )

    def test_primary_prefers_probes_for_search(self):
        self.assertEqual(Counts(comparisons=9, probes=4).primary("binary_search"), 4)
        self.assertEqual(Counts(comparisons=9, probes=4).primary("hash_lookup"), 4)

    def test_primary_falls_back_to_comparisons(self):
        self.assertEqual(Counts(comparisons=6, swaps=2).primary("merge_sort"), 6)

    def test_primary_falls_back_to_swaps_when_no_comparisons(self):
        self.assertEqual(Counts(swaps=3).primary("bubble_sort"), 3)

    def test_primary_zero_when_no_operations(self):
        self.assertEqual(Counts().primary("quick_sort"), 0)


if __name__ == "__main__":
    unittest.main()

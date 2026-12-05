import unittest
from decimal import Decimal
import numpy as np
from replay import quote, paper_stake
from sizing import Scenarios


class ReplayTests(unittest.TestCase):
    def test_ask_not_midpoint(self):
        self.assertEqual(quote()[2], Decimal("0.047"))

    def test_stake_respects_cap(self):
        stake = paper_stake(.962, .915)
        self.assertGreater(stake, 0)
        self.assertLessEqual(stake, .020000001)

    def test_unattractive_price(self):
        self.assertAlmostEqual(paper_stake(.5, .9), 0, places=6)

    def test_correlated_races_preserve_margins(self):
        scenarios = Scenarios(n=30000)
        wins = [scenarios.winners(k, ["D", "R"], [.55, .45], .8) == 0 for k in ("a", "b")]
        self.assertLess(abs(wins[0].mean() - .55), .02)
        self.assertGreater(np.corrcoef(wins)[0, 1], .05)

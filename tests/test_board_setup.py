import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from board_setup import check_placement

START = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR"


class BoardSetupTest(unittest.TestCase):
    def test_start_position_ok(self):
        self.assertEqual(check_placement(START), [])

    def test_missing_rank(self):
        self.assertIn("expected 8 ranks, found 7", check_placement("8/8/8/8/8/8/8")[0])

    def test_short_rank(self):
        p = check_placement("rnbqkbn/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR")
        self.assertTrue(any("rank 8: width 7" in x for x in p))

    def test_two_white_kings(self):
        p = check_placement("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBKR")
        self.assertIn("need exactly one K", p)

    def test_pawn_on_back_rank(self):
        p = check_placement("rnbqkbnP/pppppppp/8/8/8/8/PPPPPPP1/RNBQKBNR")
        self.assertIn("pawn on first or eighth rank", p)

    def test_bad_character(self):
        p = check_placement("rnbqkbnx/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR")
        self.assertTrue(any("bad character" in x for x in p))


if __name__ == "__main__":
    unittest.main()

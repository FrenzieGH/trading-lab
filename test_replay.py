import unittest
from replay import validate, replay

class ReplayTests(unittest.TestCase):

    def setUp(self):
        self.rows = [[60 * i, 100, 101, 99, 100, 1] for i in range(12)]
        self.rows[5][2:5] = [104, 99, 103]
        self.rows[6][1:5] = [105, 106, 99, 100]
        self.rows[7][1:5] = [107, 108, 99, 100]

    def test_next_open_and_both_fees(self):
        result, trades = replay(self.rows, 1, 0.001)
        self.assertEqual(len(trades), 1)
        self.assertEqual(trades[0][:3], [300, 360, 420])
        proceeds = 5 * 107 / 105
        self.assertAlmostEqual(result['balance'], 45 + proceeds - (5 + proceeds) * 0.001)

    def test_missing_minute(self):
        self.assertIsNone(validate(self.rows, 0, 12, 720))
        self.rows[4][0] = 180
        self.assertIn('duplicate', validate(self.rows, 0, 12, 720))

    def test_incomplete_window(self):
        self.assertEqual(replay(self.rows[:7], 1, 0)[1], [])

    def test_inactive(self):
        self.rows[2][-1] = 0
        self.assertEqual(validate(self.rows, 0, 12, 720), 'inactive minute')

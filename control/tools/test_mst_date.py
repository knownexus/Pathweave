import importlib.util
from pathlib import Path
import unittest

MODULE = Path(__file__).with_name('mst_date.py')
spec = importlib.util.spec_from_file_location('mst_date', MODULE)
mst = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mst)


class MstDateTests(unittest.TestCase):
    def test_integration_day_is_year_1_day_1(self):
        self.assertEqual(mst.to_date(0), (1, 1))
        self.assertEqual(mst.to_elapsed(1, 1), 0)

    def test_year_rolls_after_360_days(self):
        self.assertEqual(mst.to_date(359), (1, 360))
        self.assertEqual(mst.to_date(360), (2, 1))

    def test_round_trip(self):
        for elapsed in (0, 1, 338, 5680, 6228, 12345):
            self.assertEqual(mst.to_elapsed(*mst.to_date(elapsed)), elapsed)

    def test_parse_and_format(self):
        y, d, t = mst.parse('93rd era, Year 1, Day 339, 18:00 MST')
        self.assertEqual((y, d, t), (1, 339, '18:00'))
        self.assertEqual(mst.fmt(y, d, t), '93rd era, Year 1, Day 339, 18:00 MST')

    def test_invalid_dates_rejected(self):
        for bad in ('Year 1, Day 361', 'Year 0, Day 5', 'Year 2, Day 3, 25:00 MST', 'no date'):
            with self.assertRaises(ValueError):
                mst.parse(bad)

    def test_state_check(self):
        self.assertEqual(mst.check_state('**Time:** 93rd era, Year 18, Day 109, about 20:00 MST — dinner\n'), [])
        self.assertTrue(mst.check_state('**Time:** evening\n'))
        self.assertTrue(mst.check_state('no time line\n'))


if __name__ == '__main__':
    unittest.main()

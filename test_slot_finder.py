import unittest
from datetime import date

from slot_finder import find_earliest_slot, DEFAULT_START_TIMES

D1 = date(2027, 2, 1)
D2 = date(2027, 2, 2)
D3 = date(2027, 2, 3)


class TestSlotFinder(unittest.TestCase):

    def test_p1_days_ahead_zero(self):
        result = find_earliest_slot(set(), set(), D1, days_ahead=0)
        self.assertIsNone(result)

    def test_p2_first_slot_free(self):
        result = find_earliest_slot(set(), set(), D1)
        self.assertEqual(result, (D1, "08:00"))

    def test_p3_blocked_day_only(self):
        result = find_earliest_slot(set(), {D1}, D1, days_ahead=1)
        self.assertIsNone(result)

    def test_p4_first_time_booked(self):
        result = find_earliest_slot({(D1, "08:00")}, set(), D1)
        self.assertEqual(result, (D1, "10:00"))

    def test_p5_whole_day_booked(self):
        full_day = {(D1, t) for t in ("08:00", "10:00", "12:00",
                                       "14:00", "16:00", "18:00")}
        result = find_earliest_slot(full_day, set(), D1)
        self.assertEqual(result, (D2, "08:00"))

    def test_p6_first_day_blocked(self):
        result = find_earliest_slot(set(), {D1}, D1)
        self.assertEqual(result, (D2, "08:00"))

    def test_tc01_morning_booked(self):
        booked = {(D1, "08:00"), (D1, "10:00"), (D1, "12:00")}
        result = find_earliest_slot(booked, set(), D1)
        self.assertEqual(result, (D1, "14:00"))

    def test_tc02_nothing_free(self):
        booked = {(d, t) for d in (D1, D2, D3)
                  for t in DEFAULT_START_TIMES}
        result = find_earliest_slot(booked, set(), D1, days_ahead=3)
        self.assertIsNone(result)

    def test_tc03_blocked_and_full(self):
        booked = {(D2, t) for t in DEFAULT_START_TIMES}
        result = find_earliest_slot(booked, {D1}, D1)
        self.assertEqual(result, (D3, "08:00"))    


if __name__ == "__main__":
    unittest.main()
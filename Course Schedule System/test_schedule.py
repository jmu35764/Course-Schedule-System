import unittest
import csv
from schedule_item import ScheduleItem
from schedule import Schedule

class TestSchedule(unittest.TestCase):
    def test_csv_load(self):
        test01 = Schedule()
        test01.load_csv("test_csv.csv")
        self.assertEqual(len(test01._private), 11)




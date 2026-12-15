import unittest
import csv
from schedule_item import ScheduleItem
from schedule import Schedule

class TestSchedule(unittest.TestCase):

    def test_csv_load(self):
        test01 = Schedule()
        test01.load_csv("test_csv.csv")
        self.assertEqual(len(test01._private), 11)

    def test_find_section(self):
        test01 = Schedule9)
        test01.load_csv("test_csv.csv")
        subject = "BIO"
        catalog = "141"
        section = "D01"
        key = (subject, catalog, section)
        scheditem = test01.get_spef_section(key)
        self.assertIsInstance(scheditem, ScheduleItem())

    def test_nonexistent(self):
                test01 = Schedule9)
        test01.load_csv("test_csv.csv")
        subject = ""
        catalog = "141"
        section = "D01"
        key = (subject, catalog, section)
        scheditem = test01.get_spef_section(key)
        self.assertEqual(scheditem, None)






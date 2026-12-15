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
        test01 = Schedule()
        test01.load_csv("test_csv.csv")
        subject = "BIO"
        catalog = "141"
        section = "D01"
        key = (subject, catalog, section)
        scheditem = test01._private[key]
        self.assertIsInstance(scheditem, ScheduleItem)

    def test_nonexistent(self):
        test01 = Schedule()
        test01.load_csv("test_csv.csv")
        subject = "BOB"
        catalog = "141"
        section = "D01"
        #key = (subject, catalog, section)
        scheditem = test01.get_spef_section(subject, catalog, section)
        self.assertEqual(scheditem, None)

    def test_lowercase(self):
        test01 = Schedule()
        test01.load_csv("test_csv.csv")
        subject = "BIO"
        catalog = "141"
        section = "D01"
        #up_key = (subject, catalog, section)
        uppercase = test01.get_spef_section(self, subject, catalog, section)

        test02 = Schedule()
        test02.load_csv("test_csv.csv")
        subject = "bio"
        catalog = "141"
        section = "D01"
        low_key = test02.get_spef_section(self, subject, catalog, section)
        #lowercase = test01._private[low_key]
        self.assertEqual(uppercase.format_row(), lowercase.format_row())



#from csv import DictReader
import csv
from schedule_item import ScheduleItem

class Schedule:

    def __init__(self):
        #self.reader = {}
        self._private = {}
    
    
    def add_entry(self, key, item):
        self._private[key] = item
        
    
    def load_csv(self, path):
        file_handle = open(path, "r", newline = "", encoding = "utf-8-sig")
        reader = csv.DictReader(file_handle)
        for row in reader:
            item = ScheduleItem(
                subject=row["Subject"],
                catalog=row["Catalog"],
                section=row["Section"],
                component=row["Component"],
                session=row["Session"],
                units=int(row["Units"]),
                TotEnrl=int(row["TotEnrl"]),
                CapEnrl=int(row["CapEnrl"]),
                Instructor=row["Instructor"]
                )
            key = item.get_key()
            self.add_entry(key,item)
            #item.format_row()


    def get_spef_section(self, key):
        return print(self._private[key])

    #@classmethod
    def search_courses(self, subject=None, catalog=None, section=None):
        #schedule = cls
        return [item.format_row() for item in self._private.values()
            if (subject is None or item.subject == subject)
            and (catalog is None or item.catalog == catalog)
            and (section is None or item.section == section)]

    def search_instructor(self):
        instructor = input("Instructor last name: ").strip().casefold()
        #print("Instructor codde")
        return [item.format_row() for item in self._private.values()
                   if item.Instructor.split(",", 1)[0].strip().casefold()
                    == instructor]

if __name__ == "__main__":
    test_01 = Schedule()
    test_01.load_csv("courses.csv")
    #test_01.load_csv("courses.csv")
    #bio_class = test_01.get_spef_section(("BIO", "141", "D01"))
    #bio_class.format_row()
    
    #allbio = test_01.search_courses("BIO", None, None)
    test_01.search_instructor()
    #for item in allbio:
    #    item.format_row()
    #for each Schedule


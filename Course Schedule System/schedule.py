#from csv import DictReader
import csv
from schedule_item import ScheduleItem

class Schedule:

    def __init__(self):
        #self.reader = {}
        self._private = {}
    
    
    def add_entry(self, key, item):
        if key in self._private:
            print("Duplicate Found")
        else:    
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


    def get_spef_section(self, (subject, catalog, section)):
        subject = subject.strip().upper()
        catalog = catalog.strip()
        section = section.strip().upper()
        key = (subject, catalog, section)
        if key not in self._private:
            return None
        else:    
            return self._private[key].format_row()

    #@classmethod
    def search_courses(self, subject = "", catalog = "", section = ""):
        #schedule = cls
        if subject == "":
            subject = input("Subject: ").strip().upper()
        else:
            subject = subject.strip().upper()

        if catalog == "":
            catalog = input("Catalog: ").strip()
        else:
            catalog = catalog.strip()

        if section == "":
            section = input("Section: ").strip().upper()
        else:
            section = section.strip().upper()

        emp_list = []
    
        emp_list = [item.format_row() for item in self._private.values()
            if (subject == "" or item.subject == subject)
            and (catalog == "" or item.catalog == catalog)
            and (section == "" or item.section == section)]

        if len(emp_list) == 0:
            try:
                raise ValueError("Invalid Entry")
            except ValueError as e:
                return print("Error: ", e)

        else:
            return emp_list
                       

    def search_instructor(self):
        instructor = input("Instructor last name: ").strip().casefold()

        return [item.format_row() for item in self._private.values()
                   if item.Instructor.split(",", 1)[0].strip().casefold()
                    == instructor]

    def search_courses_and_instr(self, subject = "", catalog = "", section = "", instructor = ""):
        #schedule = cls
        if subject == "":
            subject = input("Subject: ").strip().upper()
        else:
            subject = subject.strip().upper()

        if catalog == "":
            catalog = input("Catalog: ").strip()
        else:
            catalog = catalog.strip()

        if section == "":
            section = input("Section: ").strip().upper()
        else:
            section = section.strip().upper()

        if instructor == "":
            instructor = input("Instructor last name: ").strip().casefold()
        else:
            instructor = instructor.strip().casefold()

        emp_list = []
    
        emp_list = [item.format_row() for item in self._private.values()
            if (subject == "" or item.subject == subject)
            and (catalog == "" or item.catalog == catalog)
            and (section == "" or item.section == section)
            and (instructor == "" or item.Instructor.split(",", 1)[0].strip().casefold() == instructor)]

        if len(emp_list) == 0:
            try:
                raise ValueError("Invalid Entry")
            except ValueError as e:
                return print("Error: ", e)

        else:
            return emp_list

if __name__ == "__main__":
    test_01 = Schedule()
    #test_01.load_csv("courses.csv")
    test_01.load_csv("courses.csv")
    print(len(test_01._private))
    print(test_01._private.size())

    #test_01.get_spef_section(("PHY", "141", "D01"))
    #bio_class.format_row()
    
    #allbio = test_01.search_courses("bio", "", "")
    #candin = test_01.search_courses_and_instr("bio", "", "", "Hardage")
    #bob = test_01.search_courses("BOB", None, None)
    #print(bob)
    #allcsc = test_01.search_courses("BIO", None, None)
    #test_01.search_instructor()
    #for item in allbio:
    #    item.format_row()
    #for each Schedule


#from csv import DictReader
import csv
from schedule_item import ScheduleItem

class Schedule:

    def __init__(self):
        self.reader = {}
        self.private = {}
    
    
    def add_entry(self, key, item):
        self.private[key] = item
        
    
    def load_csv(self, path):
        file_handle = open(path, "r", newline = "", encoding = "utf-8-sig")
        self.reader = csv.DictReader(file_handle)

        #return reader
        
        #with open(path, mode = "r", newline = "", encoding = "utf-8-sig") as file:
        #    self.reader  = csv.DictReader(file)
        #return self.reader
            #for row in self.reader:
                #print(row)
        #return self.reader

    def get_section(self, subject, catalog, section):
        print(self.private[(subject, catalog, section)])
        #Here you enter three values and it returns the section
        #This runs a filter using the subject, catalog, and secction values

    #def search():
        #involvs the use of filters, like get_section but in a broader sense


    @classmethod
    def make_hash(cls):
        #print("Hash running")
        schedule = cls()
        #print("Hash running")
        schedule.load_csv("courses.csv")
        for row in schedule.reader:
            #print("loop")
            #print(row)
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
            schedule.private[key] = item
            schedule.add_entry(key,item)
            
            print(item)

            #print(key)
            #print(key)
             #cls[key] = item


if __name__ == "__main__":
    test_01 = Schedule()
    #test_01.load_csv("courses.csv")
    test_01.make_hash()
    #test_01.get_section("BIO", "141", "D01")


from dataclasses import dataclass
import csv

@dataclass(frozen=True)
class ScheduleItem:
    subject: str
    catalog: str
    section: str
    component: str
    session: str
    units: int
    TotEnrl: int
    CapEnrl: int
    Instructor: str


    #item = ScheduleItem()
    def get_key(self):
        #Are we supposed to enter the Subject, Catalog, and Section

        #key = (self.subject.strip().upper(), self.catalog.strip(), self.section.strip().upper())
        #key = (row[self.subject], row[self.catalog], row[self.section])
        #self.subject = {row["Subject"]}
        #self.catalog = {row["Catalog"]}
        #self.section = {row["Section"]}
        key = (self.subject, self.catalog, self.section)
        return key
        #return print("(", self.subject, self.catalog, self.section ")")

    def format_row(self):
        #Print  the row based on the keys that were inserted, only value with key, not key itself
        return print(self.subject, self.catalog, self.section)



    #create @claassmethod
    #def from csv_row(cls, row:dict) -> "ScheduleItem"

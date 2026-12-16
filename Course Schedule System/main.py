import csv
from schedule_item import ScheduleItem
from schedule import Schedule

def main():
    schedule = Schedule()
    schedule.load_csv("courses.csv")
    entry = 1

    while(entry !=0):
        print("\nCOURSE SCHEDULE SYSTEM")
        print("1. Display the full schedule")
        print("2. Find a course section by full key")
        print("3. Search by any combination of key fields")
        print("4. Search by instructor surname")
        print("5. Search by key fields AND instructor surname")
        print("0. Exit")

        entry = input()

        if (entry in "123450"):
            match entry:
                case "1":
                    full_sched = [item.format_row() for item in schedule._private.values()]

                case "2":
                    subject = input("Subject: ").strip().upper()
                    catalog = input("Catalog: ").strip()
                    section = input("Section: ").strip().upper()
                    course = schedule.get_spef_section(subject, catalog, section)
                
                case "3":
                    comb_course = schedule.search_courses("", "", "")

                case "4":
                    instr_course = schedule.search_instructor()

                case "5":
                    field_instr = schedule.search_courses_and_instr("","","","")

                case "0":
                    return print("Exiting....")
                
                case _:
                    print("Invalid Entry")


if __name__ == "__main__":
    main()
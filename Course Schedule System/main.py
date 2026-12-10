import csv
from schedule_item import ScheduleItem
from schedule import Schedule

def main():
    schedule = Schedule()

    print("COURSE SCHEDULE SYSTEM")
    print("1. Display the full schedule")
    print("2. Find a course section by full key")
    print("3. Search by any combination of key fields")
    print("4. Search by instructor surname")
    print("5. Search by key fields AND instructor surname")
    print("0. Exit")

    entry = input()

    #if isinstance(entry, int)
    if (entry >= 0) or (entry <= 6)
        match entry:
            case 1:
                return schedule.load_csv(courses.csv)
            case 2:
                subject = input("Subject: ").strip().upper()
                catalog = input("Catalog: ").strip()
                section = input("Section: ").strip().upper()
                key = (subject, catalog, section)
                return schedule.get_spef_section(key)


if __name__ == "__main__":
    main()
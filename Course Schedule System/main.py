import csv
from schedule_item import ScheduleItem

def main():
    with open("courses.csv", mode = "r", newline = "", encoding = "utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            print(row)


if __name__ == "__main__":
    main()
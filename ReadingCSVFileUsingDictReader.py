import csv

with open("studentRead.csv", "r") as f:
    reader = csv.DictReader(f)

    for row in reader:
        print(row)
        print(row["Name"])
        print(row["Age"])
        print(row["Marks"])
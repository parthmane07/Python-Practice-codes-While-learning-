import csv

with open("studentRead.csv", "r") as f:
    reader = csv.reader(f)

    next(reader)  # Skip header row

    for i in reader:
        name = i[0]
        age = int(i[1])
        marks = int(i[2])

        print("Name:", name, "|", "Age:", age, "|", "Marks:", marks)
import csv

data = [
    {"Name": "Parth", "Age": 19, "Marks": 85},
    {"Name": "Rahul", "Age": 20, "Marks": 78},
    {"Name": "Amit", "Age": 19, "Marks": 92}
]

with open("studentWrite.csv", "w", newline="") as f:

    fields = ["Name", "Age", "Marks"]

    writer = csv.DictWriter(f, fieldnames=fields)

    writer.writeheader()
    writer.writerows(data)
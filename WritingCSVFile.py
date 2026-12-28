import csv

data = [
    ["Trupti", 18, 85],
    ["Nikhil", 21, 78]
]
with open("studentWrite.csv", "w", newline="") as f:  # newline="" is reccomended as It prevents unwanted extra blank lines
    writer = csv.writer(f)

    writer.writerow(["Name", "Age", "Marks"])

    writer.writerow(["Parth", 19, 85])  # Writes singlr row
    writer.writerow(["Rahul", 20, 78])

    writer.writerows(data)  # Writes multiple rows
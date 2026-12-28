import csv

with open("Students.csv", "r") as f:
    read = csv.reader(f)
    next(read)

    total_marks_class = 0
    no_of_student = 0
    highest_avg_marks = 0
    highest_scorer = ""
    lowest_avg_marks = 100
    lowest_scorer = ""
    count_of_avg_above_60 = 0
    results = []
    no_of_stu_passed = 0
    no_of_stu_failed = 0

    for i in read:
        name = i[0]
        python = int(i[1])
        sql = int(i[2])
        math = int(i[3])

        total_marks_ind = python + sql + math
        avg_marks_ind = total_marks_ind / 3

        total_marks_class += total_marks_ind
        no_of_student += 1

        avg_marks_class = total_marks_class / no_of_student

        if avg_marks_ind > highest_avg_marks:
            highest_avg_marks = avg_marks_ind
            highest_scorer = name

        if avg_marks_ind < lowest_avg_marks:
            lowest_avg_marks = avg_marks_ind
            lowest_scorer = name

        if avg_marks_ind > 60:
            count_of_avg_above_60 += 1

        if python > 35 and sql > 35 and math > 35:
            result = "Pass"
            no_of_stu_passed += 1
        else:
            result = "Fail"
            no_of_stu_failed += 1

        results.append({
            "Name": name,
            "Total": total_marks_ind,
            "Average": avg_marks_ind,
            "Result": result
        })

    print(results)

with open("Results.csv", "w", newline="") as f:
    hadings = ["Name", "Total", "Average", "Result"]
    write = csv.DictWriter(f, fieldnames=hadings)
    write.writeheader()

    write.writerows(results)


print("Total no of students:", no_of_student)
print("Class average:", avg_marks_class)
print("Topper name and marks:", highest_scorer, highest_avg_marks)
print("Lowest scorer name and marks:", lowest_scorer, lowest_avg_marks)
print("Number of students with an average above 60:", count_of_avg_above_60)
print("Number of students who passed:", no_of_stu_passed)
print("Number of students who failed:", no_of_stu_failed)
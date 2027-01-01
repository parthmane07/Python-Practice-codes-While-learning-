students = {
    "Aman": [78, 85, 90, 67],
    "Riya": [92, 88, 95, 91],
    "Rushi": [35, 45, 50, 37],
    "Shreya": [65, 70, 72, 68]
}


def average_marks_of_stu():
    highest_marks = 0
    highest_scorer = ""
    for i in students:
        avg = avg = sum(students[i]) / len(students[i])
        print("Avg of", i, "is", avg)
        if avg > highest_marks:
            highest_marks = avg
            highest_scorer = i

    print("Highest scorer is", highest_scorer, "With avg of", highest_marks)
        
average_marks_of_stu()


def stud_below_40_marks():
    below_40_stu = []
    for i in students:
        for j in range(4):
            if students[i][j] < 40:
                below_40_stu.append(i)
                break

    print(below_40_stu)

stud_below_40_marks()


def avg_of_class():
    total_avg = 0
    count = 0
    for i in students:
        avg = sum(students[i]) / len(students[i])
        total_avg += avg
        count += 1

    print("Average of class is:", total_avg/count)

avg_of_class()
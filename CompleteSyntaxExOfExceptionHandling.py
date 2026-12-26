try:
    sub1 = int(input("Enter marks for sub1: "))
    sub2 = int(input("Enter marks for sub2: "))
    sub3 = int(input("Enter marks for sub3: "))

    if sub1 < 0 or sub2 < 0 or sub3 < 0:
        raise ValueError("Marks cannot be negative")

    elif sub1 > 100 or sub2 > 100 or sub3 > 100:
        raise ValueError("Marks cannot exceed 100")

except ValueError as e:
    print(e)

else:
    print("Average is:", (sub1 + sub2 + sub3) / 3)

finally:
    print("Program ended...")
try:
    i = 0
    numbers = []
    while i < 5:
        num = int(input("Enter number:"))
        numbers.append(num)
        i += 1

    print(numbers)
    indx = int(input("Enter index:"))
    print(numbers[indx])

except ValueError:
    print("Enter valid value...")

except IndexError:
    print("Enter a valid index...")


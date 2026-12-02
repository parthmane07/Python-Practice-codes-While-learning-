def mRaiseToPowern(m, n):
    if m == 0 and n == 0:
        return "Undefined"
    elif m == 0:
        return 0
    elif n == 0:
        return 1
    else:
        power = m**n
        return power


print(mRaiseToPowern(2, 10))
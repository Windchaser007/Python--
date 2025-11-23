def least_muyiple(x,y):
    if x > y:
        greater = x
    else:
        greater = y

    num = greater

    while True:
        if (num % x == 0) and (num % y == 0):
            break
        else:
            num += 1
    return num

print(least_muyiple(54,24))
        
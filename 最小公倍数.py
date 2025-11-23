def least_mutiple(x,y):
    if x > y:
        bigger = x
    else:
        bigger = y

    for i in range(bigger,x*y+1):
        if (i % x == 0) and (i % y == 0):
            return i

print(least_mutiple(54,24))    
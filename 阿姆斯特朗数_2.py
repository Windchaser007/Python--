left = int(input("请输入左边界:"))
right = int(input("请输入右边界:"))

for i in range(left,right+1):
    n = len(str(i))
    sum = 0
    temp = i

    while temp > 0:
        dight = temp % 10
        sum += dight ** n
        temp //= 10

    if sum == i:
        print("{}\t".format(i))



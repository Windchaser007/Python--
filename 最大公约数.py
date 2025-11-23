def hcf(x,y):
    if x > y:
        smaller = y
    else:
        smaller = x

    for i in range(1,smaller+1):
        if (x % i == 0 ) and (y % i == 0):
            hcf = i
    return hcf      #此处return不要与hcf平行，如果平行，会导致永远只返回1，即循环提前结束

num1 = int(input("请输入第一个整数:"))
num2 = int(input("请输入第二个整数:"))

print("{}和{}的最大公约数为{}".format(num1,num2,hcf(num1,num2)))
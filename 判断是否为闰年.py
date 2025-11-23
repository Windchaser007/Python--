year = int(input("请输入年份:"))
if year % 4 == 0:
    if year % 100 == 0:
        if year % 400 == 0:
            print(f"{year}是闰年！")
        else:
            print(f"{year}不是闰年！")    #只有条件3不满足
    else:
        print(f"{year}是闰年！")     #条件1满足，条件2不满足
else:
    print("{}不是闰年!".format(year))     #只有条件1不满足

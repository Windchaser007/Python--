nums = int(input("请输入一个整数:"))
if nums > 1:
    for i in range(2,nums):
        if nums % i == 0:
            print("{}不是质数!".format(nums))
            break
    else:
        print("{}是质数!".format(nums))
        
else:
    print("{}是质数!".format(nums))
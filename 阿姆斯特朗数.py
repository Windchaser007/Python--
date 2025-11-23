nums = int(input("请输入一个整数:"))

n = len(str(nums))
sum = 0

temp = nums
while temp > 0:
    dight = temp % 10     #此处一定是temp除10的余数因为后面是temp的值在变
    sum += dight ** n
    temp //= 10

if nums == sum:
    print("{}是阿姆斯特朗数！".format(nums))
else:
    print("{}不是阿姆斯特朗数！".format(nums))

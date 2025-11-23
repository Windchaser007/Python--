def find_list(n):
    if n <= 1:
        return n
    else:
        return find_list(n-1) + find_list(n-2)
    
nums = int(input("请问您要输出几项数字:"))

if nums < 0:
    print("请输入正数!")
else:
    print("斐波那契数列:\n")
    for i in range(1,nums+1):
        print(f"{find_list(i)}")


lower = int(input("请输入左边界:"))
upper = int(input("请输入右边界:"))

for i in range(lower,upper + 1):
    if i > 1:
        for n in range(2,i):
            if i % n == 0:      #for—else结构当if条件成立时break跳出for循环else不运行
                break
        else:                   #当if条件不成立时，else下面的代码正常运行
            print(i)

    

        
    

x = int(input("请输入x的值:"))
y = int(input("请输入y的值:"))

temp = x   #将x赋给temp
x = y    #将y赋给x
y = temp  #通过temp将x赋给y

print(f"交换后变量x为{x}\n变量y为{y}")


"""一种更加优雅的方法"""
x = int(input("请输入x的值:"))
y = int(input("请输入y的值:"))

x,y = y,x

print(f"交换后变量x为{x}\n变量y为{y}")
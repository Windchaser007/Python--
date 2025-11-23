import cmath

def get_fuction_number(numbers):
    while True:
        try:
            return input(numbers)
        except:
            print("请输入有效数字")

def panbieshi(a,b,c):
    panbieshi=b*b - 4*a*c
    if panbieshi > 0:
        x1=-b + cmath.sqrt(panbieshi) / (2*a)
        x2=-b - cmath.sqrt(panbieshi) / (2*a)
        return x1,x2

    elif panbieshi == 0:
        x = -b / 2*a
        return x
    
    else:
        print("该方程无解")


def main():
    a=get_fuction_number("请输入数字a")
    if a == 0:
        print("a不能为零!")
    b=get_fuction_number("请输入数字b")
    c=get_fuction_number("请输入数字c")

    x1,x2=panbieshi(a,b,c)
    print(f"方程的两个解为{x1}和{x2}")

if __name__ =='__main__':
    main()


    
        

    
    
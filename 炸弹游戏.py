import random

n = random.randint(0,100)

while True:
    guess = int(input("请输入一个0到100的随机数:"))
    if n == guess:
        print("炸弹爆炸了！")
        break
    elif n > guess:
        print(f"这个数字比{guess}大")
        continue
    else:
        print(f"这个数字比{guess}小")
        continue





def find_fish():
    fish = 1
    while True:
        total = fish
        for _ in range(5):       #此处指for循环将执行5次
            if (total - 1) % 5 != 0:
                break
            else:
                total = (total - 1) / 5 * 4 
        else:
            return fish
        fish += 1

print(find_fish())
        
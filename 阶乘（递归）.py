def jie_cheng(i):
    if i == 1:
        return 1
    else:
        return i * jie_cheng(i-1)     #递归算法

print(jie_cheng(5))
    

    


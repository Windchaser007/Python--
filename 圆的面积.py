import math

def count_area(r):
    s = math.pi * (r*r)
    return s

r = 5
s = count_area(r)
print(f"半径为{r}的圆面积为{s}")
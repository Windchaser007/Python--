def triangle_area():
    s1 = float(input("请输入第一条边长："))
    s2 = float(input("请输入第二条边长："))
    s3 = float(input("请输入第三条边长："))

    #计算三边周长的一半
    c = (s1 + s2 + s3) /2

    s = (c * (c-s1) * (c-s2) * (c-s3)) ** 0.5
    return s

print(f"三角形面积为；{triangle_area()}")
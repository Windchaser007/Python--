def string(chars):
    if len(chars) == len(set(chars)):
        return True
if string(input()):
    print("YES")
else:
    print("NO")

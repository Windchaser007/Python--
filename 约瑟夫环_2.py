persons = list(range(1,31))
i = 0

while len(persons) > 15:
    i += 8
    if i >= len(persons):
        i -= len(persons)

    print("下船的人编号为:{}".format(persons[i]))
    del persons[i]
persons = [i for i in range(1,31)]
dropped = 0
while dropped < 15:
    print(f"下船的人编号为:{persons[8]}")
    dropped += 1

    persons = persons[9:] + persons[0:8]
    print("剩下的编号为:")
    print(sorted(persons))


    
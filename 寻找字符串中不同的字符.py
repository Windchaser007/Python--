def find_char(str1,str2):
    from collections import Counter
    count_1 = Counter(str1)
    count_2 = Counter(str2)

    different_char = set((count_1-count_2)|(count_1-count_2))       #运用了Counter的集合运算

    print(different_char)

find_char(input(),input())
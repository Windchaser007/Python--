import random

"""random.random（）"""
#随机返回一个位于0到1的小数
number = random.random()

"""random.randint(a,b)"""
#随机返回一个位于a到b之间的整数（包括a，b）
number_1 = random.randint(1,6)

"""random.choice(sequence)"""
#用于从序列中随机选择一个元素
list = [1,3,4,2,5,7]
randoms_number = random.choice(list)
print(randoms_number)

"""random.shuffle(sequence)"""
#用于将序列中的元素进行随机排序
list_1 = [1,7,4,0,34,64,22]
random.shuffle(list_1)
print(list_1)


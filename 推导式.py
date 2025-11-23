#列表推导式
names=['kaka','kobe','yutobe','kimi']
name_read=[name.upper() for name in names if len(names) > 3]
print(name_read)

#字典推导式
lists=['kaka','kobe','yutobe','kimi']
listdemo={key:len(lists) for key in lists}
print(listdemo)

#集合推导式
setnew={i**2 for i in range(10)}
print(setnew)

#元组推导式
a=(x for x in range(1,10))
print(tuple(a))
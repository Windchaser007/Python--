def find_index(l,st,su):
  result = None
  if len(st) != l:
    return None
  else:
    for i in range(len(st)):
      lost = su - st[i]
      if lost in st[i+1:]:
        j = i + 1 + st[i+1:].index(lost)
        if result == None or i < result[0]:
          result = (i,j) 

    if result:
      print(f"{result[0]} {result[1]}")
        
length = int(input())
arr = list(map(int,input().split()))
target = int(input())

find_index(length,arr,target)
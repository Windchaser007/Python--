"""有5个人围成1圈,从第一个人开始报数,数到3的那个人出列,最后剩下的那个人编号是多少?"""
from collections import deque

def listy(n,m):
    """n为总人数,m为数到第几个"""
    #初始化队列
    dq = deque(range(1,n+1))
    while len(dq) > 1:
        #向左旋转队列，将前m-1个数转到队尾
        dq.rotate(-(m-1))
        dq.popleft()
    return dq[0]

print(listy(5,3))

        


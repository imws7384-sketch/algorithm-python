from collections import deque
import sys
input = sys.stdin.readline

num = int(input())
y = deque()
for _ in range(num):
  k=list(input().split())
  if k[0]=="push":
    y.append(int(k[1]))
  elif k[0]=="pop":
    if y:
      print(y.popleft())
    else:
      print(-1)
    
  elif k[0]=="size":
    print(len(y))
  elif k[0]=="empty":
    if y:
      print(0)
    else:
      print(1)
  elif k[0]=="front":
    if y:
      z=y[0]
      print(z)
    else:
      print(-1)
  elif k[0]=="back":
    if y:
      print(y[-1])
    else:
      print(-1)

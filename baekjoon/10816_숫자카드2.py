import sys
input = sys.stdin.readline

n = int(input())
x = list(map(int,input().split()))
m = int(input())
y = list(map(int,input().split()))

d={}
for a in x:
    if a in d:
        d[a]+=1
    else:
        d[a]=1
        
for b in y:
    if b in d:
        print(d[b],end=' ')
    else:
        print(0, end = ' ')

cnt= int(input())
n= list(map(int,input().split()))
n.sort()
k=0
total=0

for p in n:
    k += p
    total += k
print(total)

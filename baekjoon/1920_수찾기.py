import sys
input = sys.stdin.readline

X = int(input())
N = set(map(int, input().split()))
Y = int(input())
M = list(map(int, input().split()))

for m in M:
    if m in N:
        print(1)
    else:
        print(0)

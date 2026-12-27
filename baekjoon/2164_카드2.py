from collections import deque

n = int(input())
q = deque(range(1, n + 1))

while len(q) > 1:
    q.popleft()
    k = q.popleft()
    q.append(k)

print(q.pop())

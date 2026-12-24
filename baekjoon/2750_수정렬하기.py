# 백준 2750 수 정렬하기
# 배운 점: j=+1은 1을 더하는 게 아니라 1을 저장하는 것

# 풀이 1: sort() 사용
x = int(input())
y = []
for _ in range(x):
    y.append(int(input()))

y.sort()
for n in y:
    print(n)

# 풀이 2: 버블 정렬
# for i in range(x):
#     for j in range(x - 1 - i):
#         if y[j] > y[j+1]:
#             y[j], y[j+1] = y[j+1], y[j]

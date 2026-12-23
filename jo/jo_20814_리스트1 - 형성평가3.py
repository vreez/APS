N = int(input())
li = []
for i in range(N):
    num = int(input())
    if num % 2 == 0:
        li.append(num)
print(*li)
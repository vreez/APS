N = int(input())
li = []
for i in range(N):
    num = int(input())
    if num % 2 == 0:
        li.append(num//2)
    else:
        li.append(num*2)
print(*li)
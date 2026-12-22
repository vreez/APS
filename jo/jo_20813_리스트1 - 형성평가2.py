li = []

for i in range(5):
    num = int(input())
    li.append(num)
new = li[::-1]
ans =[new[0], new[2], new[4]]

print(*ans)
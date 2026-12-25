N = int(input())
li = []
for i in range(N):
    num = int(input())
    li.append(num)
new = li
one = new[1]
two = new[-2]
new[1] = two
new[-2] = one
print(*new)

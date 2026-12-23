N = int(input())

li =[]
for i in range(N):
    num = int(input())
    li.append(num)
print(sum(li)//N)
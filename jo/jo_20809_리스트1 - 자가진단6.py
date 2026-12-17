li = []
while True:
    num = int(input())
    if num == 0:
        break
    else:
        li.append(num)
new = li[::-1]
for i in range(len(new)):
    print(new[i])
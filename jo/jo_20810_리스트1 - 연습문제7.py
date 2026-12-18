li = []
count = 0
while True:
    count += 1
    num = int(input())
    if num == 0:
        break
    else:
        if count % 2 != 0:
            li.append(num)
for i in range(len(li)):
    print(li[i], end=" ")

li = list(map(int, input().split()))

for i in range(len(li)):
    if li[i] % 2 != 0:
        print(li[i])
li = list(map(int, input().split()))
ans = []
for i in range(len(li)):
    if li[i] % 2 == 0:
        ans.append(li[i])
print(*ans)
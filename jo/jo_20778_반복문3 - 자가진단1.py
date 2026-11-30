plus = 0
minus = 0
while True:
    N = int(input())
    if N == 0:
        break
    else:
        if N > 0:
            plus += N
        else:
            minus += N

print(plus)
print(minus)

odd = 0
even = 0
while True:
    N = int(input())
    if N == 0:
        break
    else:
        if N % 2 != 0:
            odd += N
        else:
            even += N

print("odd : {}".format(odd))
print("even : {}".format(even))
            
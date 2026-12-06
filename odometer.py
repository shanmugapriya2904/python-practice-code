t = int(input())

for _ in range(t):
    n = int(input())
    p = n // 1000

    while p <= 999:
        a, b, c = p // 100, (p // 10) % 10, p % 10
        pal = p * 1000 + c * 100 + b * 10 + a

        if pal > n:
            break
        p += 1

    if p <= 999:
        print(str(pal).zfill(6), pal - n)
    else:
        print("000000", 1000000 - n) 
n = int(input())
a = list(map(int, input().split()))

t = sum(a)

if t % n != 0:
    print(-1)

else:
    avg = t // n
    bal = 0
    mov = 0

    for x in a[:-1]:
        bal += x - avg
        mov += abs(bal)

    print(mov)
n = int(input())
a = list(map(int, input().split()))

b = 1
s = 1
c = 1
cur = 1

for i in range(1, n):

    if a[i] > a[i - 1]:
        c += 1
    else:
        c = 1
        cur = i + 1

    if c > best:
        best = c
        s = cur

print(b, s)
n = int(input())
r = list(map(int, input().split()))
p = set()
pro = 0
for x in r:
    if x < 1 or x > n or x in p:
        pro += 1
    else:
        p.add(x)
ab = []
for i in range(1, n + 1):
    if i not in p:
        ab.append(str(i))
if len(ab) == 0:
    print("Absent: none")
else:
    print("Absent:", " ".join(ab))

print("Proxy:", pro)
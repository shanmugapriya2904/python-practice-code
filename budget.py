n, b = map(int, input().split())
a = list(map(int, input().split()))

pre = 0
count = 0
long = 0

freq = {0: 1}
first = {0: 0}

for i in range(1, n + 1):

    pre += a[i - 1]
    req = pre - b

    count += freq.get(req, 0)

    if req in first:
        length = i - first[req]

        if length > long:
            long = length

    freq[pre] = freq.get(pre, 0) + 1

    if pre not in first:
        first[pre] = i

if count == 0:
    print("NO STREAK")
else:
    print(count, long)
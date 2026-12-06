t = int(input())
for _ in range(t):
    code = input().strip()
    a = list(code)
    i = len(a) - 2
    while i >= 0 and a[i] >= a[i + 1]:
        i -= 1
    if i == -1:
        print("NO UPGRADE")
    else:
        j = len(a) - 1
        while a[j] <= a[i]:
            j -= 1
        a[i], a[j] = a[j], a[i]
        left = i + 1
        right = len(a) - 1
        while left < right:
            a[left], a[right] = a[right], a[left]
            left += 1
            right -= 1
        new = "".join(a)
        dif = int(new) - int(code)
        print(new, dif)
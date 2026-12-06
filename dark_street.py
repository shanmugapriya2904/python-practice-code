s = input()

a = 0
b = 0
count = 0
curr = 0

for i in range(len(s)):
    if s[i] == '0':
        if count == 0:
            curr = i + 1
        count += 1

        if count > a:
            a = count
            b = curr
    else:
        count = 0

if a == 0:
    print("ALL LIT")
else:
    print(a, b)
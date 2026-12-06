message = input().lower()

grp = {
    '2': 'abc',
    '3': 'def',
    '4': 'ghi',
    '5': 'jkl',
    '6': 'mno',
    '7': 'pqrs',
    '8': 'tuv',
    '9': 'wxyz'
}

key = {}
pos = {}

for k in grp:
    for i in range(len(grp[k])):
        ch = grp[k][i]
        key[ch] = k
        pos[ch] = i + 1

res = []
total = 0
prev = ''

for ch in message:

    if ch == ' ':
        res.append('0')
        total += 1
        prev = ''

    else:
        k = key[ch]
        count = pos[ch]

        res.append(k * count)
        total += count

        if k == prev:
            total += 2

        prev = k

print(" ".join(res))
print(total)
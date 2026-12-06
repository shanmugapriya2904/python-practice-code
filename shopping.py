s = input().strip()
req = len(set(s))
freq = {}
left = 0
best = len(s) + 1
start = 0

for right in range(len(s)):
    ch = s[right]
    freq[ch] = freq.get(ch, 0) + 1

    while len(freq) == req:
        window = right - left + 1

        if window < best:
            best = window
            start = left

        x = s[left]
        freq[x] -= 1

        if freq[x] == 0:
            del freq[x]

        left += 1

print(best, start + 1)
print(s[start:start + best])
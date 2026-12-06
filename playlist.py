n = int(input())
songs = input().split()

last = {}
left = 0
start = 0
len = 0

for right in range(n):

    song = songs[right].lower()

    if song in last and last[song] >= left:
        left = last[song] + 1

    last[song] = right

    len = right - left + 1

    if len > len:
        len = len
        start = left

print(len)
print(" ".join(songs[start:start + len]))
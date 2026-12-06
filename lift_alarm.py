capacity = int(input())
n = int(input())
weights = list(map(int, input().split()))

total = 0
inside = 0

for w in weights:
    if total + w > capacity:
        break
    total += w
    inside += 1

if inside == n:
    print("ALL IN", total)
else:
    print(inside, total, "WAITING", n - inside)
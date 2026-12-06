n = int(input())
col = 0
for i in range(n):
    name, taken, ret = input().split()
    taken = int(taken)
    ret = int(ret)
    if ret < taken:
        print(name + ": INVALID")
    else:
        days = ret - taken
        fine = 0
        if days > 14:
            first = min(days - 14, 7)
            fine += first * 2
            if days > 21:
                fine += (days - 21) * 5
        if fine > 100:
            fine = 100
        col += fine
        print(name + ":", days, "days, fine", fine)
print("Collected:", col)
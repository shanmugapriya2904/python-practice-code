n = int(input())
inside = {}
col = 0
for i in range(n):
    action, car, time = input().split()
    hour, min = map(int, time.split(':'))
    curr = hour * 60 + min
    if action == "IN":
        if car in inside:
            print(car, "ALREADY INSIDE")
        else:
            inside[car] = curr
    else:
        if car not in inside:
            print(car, "NOT FOUND")
        else:
            dur = curr - inside[car]
            del inside[car]
            hours = (dur + 59) // 60
            if hours < 1:
                hours = 1
            fee = 20 + (hours - 1) * 10
            col += fee
            print(car, "paid", fee, "for", dur, "min")
print("Still inside:", len(inside))
print("Collected:", col)
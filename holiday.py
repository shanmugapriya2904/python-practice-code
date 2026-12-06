date = input()
day = int(date[:2])
m = int(date[3:])

d = [31, 28, 31, 30, 31, 30,
        31, 31, 30, 31, 30, 31]

week = ["Monday", "Tuesday", "Wednesday",
            "Thursday", "Friday", "Saturday", "Sunday"]

if m < 1 or m > 12 or day < 1:
    print("Invalid Date")

elif day > d[m - 1]:
    print("Invalid Date")

else:
    n = day

    for i in range(m - 1):
        n += d[i]

    ind = (3 + n - 1) % 7
    weekday = week[ind]

    if ind == 5 or ind == 6:
        status = "Holiday"
    else:
        status = "Working"

    print(weekday, "Day", n, status)
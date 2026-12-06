n = int(input())
topper = ''
top = -1
for i in range(n):
    data = input().split()
    name = data[0]
    marks = list(map(int, data[1:]))
    fail = 0
    index = -1
    for j in range(5):
        if marks[j] < 35:
            fail += 1
            index = j
    if fail == 1 and marks[index] >= 30:
        marks[index] = 35
        res = "PASS (Grace)"
    elif fail == 0:
        res = "PASS"
    else:
        res = "FAIL"
    total = sum(marks)
    print(name + ": Total " + str(total) + ", " + res)
    if res != "FAIL" and total > top:
        top = total
        topper = name
if topper == '':
    print("Topper: none")
else:
    print("Topper:", topper)
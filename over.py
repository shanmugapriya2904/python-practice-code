b = input().split()

t = 0
w = 0
r = 0
l = 0
over = 1

for ball in b:

    if ball == "Wd" or ball == "Nb":
        r += 1
        t += 1

    elif ball == "W":
        w += 1
        l += 1

    else:
        x = int(ball)
        r += x
        t += x
        l += 1

    if l == 6:
        print("Over", str(over) + ":",
              str(r) + " runs,",
              "Score", str(t) + "/" + str(w))

        over += 1
        r = 0
        l = 0

if l > 0:
    print("Over", over, "(" + str(l) + " balls):",
          str(r) + " runs,",
          "Score", str(t) + "/" + str(w))
codes = input().upper().split()
menu = {
    'T': ('Tea', 10),
    'C': ('Coffee', 15),
    'S': ('Samosa', 12),
    'V': ('Vada', 8),
    'P': ('Puff', 20)
}
qty = {'T': 0, 'C': 0, 'S': 0, 'V': 0, 'P': 0}
inv = 0
ttl = 0
for code in codes:
    if code in menu:
        qty[code] += 1
    else:
        inv += 1
for code in ['T', 'C', 'S', 'V', 'P']:
    if qty[code] > 0:
        name, price = menu[code]
        amt = qty[code] * price
        ttl += amt
        print(name, "x", qty[code], "=", amt)
print("Invalid codes:", inv)
print("Total:", ttl)
files = [3, 5, 7, 9]
total = 0

while len(files) > 1:
    files.sort()
    a = files[0]
    b = files[1]
    cost = a + b
    print(a, "+", b, "=", cost)
    total = total + cost
    files = files[2:]
    files.append(cost)

print("total =", total)

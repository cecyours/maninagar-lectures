for i in range(1, 4):
    for j in range(1, 6):
        print("i =", i, "j =", j)

for i in range(1, 4):
    for j in range(1, 6):
        print(i * j, end=" ")
    print()

row = 4
for i in range(1, row + 1):
    for j in range(i):
        print("*", end= " ")
    print()


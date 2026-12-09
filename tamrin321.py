for row in range(1, 6):
    for space in range(5 - row):
        print(" ", end="")
    for star in range(2 * row - 1):
        print("*", end="")
    print()
for row in range(4, 0, -1):
    for space in range(5-row):
        print(" ", end="")
    for star in range(2*row-1):
        print("*", end="")
    print()
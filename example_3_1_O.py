numbers = input().split()

for i in range(len(numbers) - 1):
    if i < 1:
        x, y = (int(numbers[0]), int(numbers[1]))
        a, b = (x, y) if x > y else (y, x)
        while b != 0:
            a, b = b, a % b
        nod = a
    else:
        y = int(numbers[i + 1])
        a, b = (nod, y) if nod > y else (y, nod)
        while b != 0:
            a, b = b, a % b
        nod = a
print(nod)
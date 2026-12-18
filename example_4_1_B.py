def gcd(x, y):
    a, b = (x, y) if x > y else (y, x)
    while b != 0:
        a, b = b, a % b
    return a
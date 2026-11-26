spisok = input().split()
stek = []

for i in spisok:
    if i in ("+", "-", "*", "/"):
        b = stek.pop()
        a = stek.pop()
        if i == "-":
            result = a - b
        elif i == "+":
            result = a + b     
        elif i == "*":
            result = a * b
        elif i == "/":
            result = a // b
        stek.append(result)
    elif i in ("~"):
        a = stek.pop()
        b = a * -1
        stek.append(int(b))
    elif i in ("#"):
        a = stek.pop()
        stek.append(int(a))
        stek.append(int(a))
    elif i in ("!"):
        fact = 1
        a = stek.pop()
        if a == 0:
            fact = 1
        else:
            for y in range(1, a + 1):
                fact *= y
        stek.append(int(fact))
    elif i in ("@"):
        a = stek.pop()
        b = stek.pop()
        c = stek.pop()
        stek.append(int(b))
        stek.append(int(a))
        stek.append(int(c))
    elif i.isdigit():
        stek.append(int(i))    
print(stek[-1])            
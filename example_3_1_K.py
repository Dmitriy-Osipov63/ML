novosti = []
n = int(input())
for i in range(n):
    row = input()
    novosti.append(row)
poisk = input()
for i in novosti:
    if poisk.lower() in i.lower():
        print(i)
n = int(input())
numbers = []
for i in range(n):
    k = int(input())
    numbers.append(k)
stepen = int(input())
for number in numbers:
    print(number ** stepen)
n = int(input())
count = 0
for i in range(n):
    text = input()
    count += text.count("зайка")
print(count)
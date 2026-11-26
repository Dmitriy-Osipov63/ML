line = input()
palindrom = True
for i in range(len(line)):
    if line[i] != line[(i + 1) * -1]:
        palindrom = False
if palindrom:
    print("YES")
else:
    print("NO")
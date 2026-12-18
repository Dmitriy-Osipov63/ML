N = int(input())
M = int(input())
list1 = set()
list2 = set()
for _ in range(N + M):
    name = input()
    if name in list1:
        list2.add(name)
    else:
        list1.add(name)

result = list1 ^ list2
if len(result) != 0:  
    print("\n".join(sorted(result)))
else:
    print('Таких нет')
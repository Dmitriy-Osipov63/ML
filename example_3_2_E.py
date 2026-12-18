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
    print(len(result))
else:
    print('Таких нет')

# list1size = int(input())
# list2size = int(input())

# porridge_eaters = {}

# for _ in range(list1size + list2size):
#     eater = input()
#     porridge_eaters[eater] = porridge_eaters.get(eater, 0) + 1

# one_porridge_lovers = []

# for eater in porridge_eaters:
#     if porridge_eaters[eater] == 1:
#         one_porridge_lovers.append(eater)

# if len(one_porridge_lovers) != 0:
#     print(len(one_porridge_lovers))
# else:
#     print('Таких нет')
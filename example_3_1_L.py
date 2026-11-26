porridges = ['Манная', 'Гречневая', 'Пшённая', 'Овсяная', 'Рисовая']

days = int(input())
for day in range(days):
    print(porridges[day % len(porridges)])

# dishes = ['Манная', 'Гречневая', 'Пшённая', 'Овсяная', 'Рисовая']
# n = int(input())
# k = len(dishes)
# day = n % k
# week = n // k
# count = 0
# while count != n:
#     for i in dishes:
#         print(i)
#         count += 1
#         if count == n:
#             break
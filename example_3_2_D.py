N = int(input())
M = int(input())
mannay = set()
ofsyannay = set()
for _ in range(N):
    mannay.add(input())
for _ in range(M):
    ofsyannay.add(input())
result = mannay & ofsyannay
if len(result) != 0:  
    print(len(result))
else:
    print('Таких нет')
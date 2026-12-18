n = int(input())
letters, k = set(), set()

for i in range(n):
    word = input()
    letters |= set(word.split())
print("\n".join(letters))
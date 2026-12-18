word1 = input()
letters1 = set(word1)
word2 = input()
letters2 = set(word2)
p = letters1 & letters2
print("".join(p))
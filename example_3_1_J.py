letters = []
counts = []
while (row := input()) != "ФИНИШ":
    for letter in row:
        letter = letter.lower()
        if letter == " ":
            continue
        elif letter in letters:
            index = letters.index(letter)
            counts[index] += 1
        else:
            letters = letters.append(letter)
            counts = counts.append(1)

best_request = max(counts)
best_letter = None
for letter, c in zip(letters, counts):
    if c == best_request:
        if best_letter is None or letter < best_letter:
            best_letter = letter

print(best_letter)
line = []
while text := input():
    if text.startswith("#"):
        continue
    if text.find("#") + 1:
        line.append(text[:text.find("#")])
    else:
        line.append(text)
for i in range(len(line)):
    print(line[i])
n = int(input())
list = []
for i in range(n):
    text = input()   
    if text.find("зайка") == -1:
        list.append("Заек нет =(")
    else:
        list.append(text.find("зайка") + 1)
for i in range(len(list)):
    print(list[i])
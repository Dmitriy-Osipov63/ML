numbers = list(input())
count = 0
next_numb = numbers[0]
for number in numbers: 
    if next_numb == number:
        count += 1
    else:
        print(next_numb, count)
        next_numb = number
        count = 1
print(next_numb, count)
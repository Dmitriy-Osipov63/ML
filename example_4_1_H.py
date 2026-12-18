def fragments(numbers):
    if not numbers:
        return []

    result = [[numbers[0]]]

    for i in range(1, len(numbers)):
        if numbers[i] < numbers[i - 1]:
            result.append([numbers[i]])
        else:
            result[-1].append(numbers[i])
    
    return result


# def fragments(numbers):
#     if not numbers:
#         return []
    
#     result = [[]]
    
#     for number in numbers:
#         if not result[-1] or number > result[-1][-1]:
#             result[-1].append(number)
#         else:
#             result.append([number])
    
#     return result
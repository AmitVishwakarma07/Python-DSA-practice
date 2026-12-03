numbers = [1, 2, 3, 2, 4, 2, 5, 3, 3, 3]
lst = {}
for num in numbers:
    if num not in lst:
        lst[num] =1
    else:
        lst[num]+=1

maximum = 0
result = None
for num in lst:
    if lst[num] > maximum:
        maximum = lst[num]
        result = num
print(result)


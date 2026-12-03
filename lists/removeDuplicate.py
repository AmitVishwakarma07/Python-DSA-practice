numbers = [10, 20, 10, 30, 20, 40, 50, 30]
seen = {}
for num in numbers:
    if num in seen:
        seen[num] +=1
    else:
        seen[num] = 1

result = []
for num in seen:
    if seen[num] ==1:
        result.append(num)
print(result)
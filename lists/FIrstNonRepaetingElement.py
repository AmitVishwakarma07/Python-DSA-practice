numbers = [10, 20, 10, 30, 20, 40, 30]
seen = {}

for num in numbers:
    if num in seen:
        seen[num] += 1
    else:
        seen[num] = 1

for num in numbers:
    if seen[num] == 1:
        print(num)
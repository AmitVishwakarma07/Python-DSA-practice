numbers = [10, 20, 30, 40, 50]
total = 0
for i in range(len(numbers)):
    total = total+ numbers[i]
print(total)
for num in numbers:
    total+=num
print(total)
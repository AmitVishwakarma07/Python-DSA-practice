numbers = [1, 2, 4, 5, 6, 7]

for i in range(len(numbers) - 1):
    if numbers[i + 1] - numbers[i] > 1:
        print(numbers[i] + 1)
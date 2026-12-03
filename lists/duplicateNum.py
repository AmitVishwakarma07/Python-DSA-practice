# type 1 solution

# numbers = [10, 20, 30, 40, 20, 50]

# for i in range(len(numbers)):
#     for j in range(i + 1, len(numbers)):
#         if numbers[i] == numbers[j]:
#             print(numbers[i])


# type 2 solution

# numbers = [10, 20, 30, 40, 20, 50]
# seen = set()
# for num in numbers:
#     if num in seen:
#         print(num)
#         break
#     seen.add(num)

# type 3 solution
numbers = [10, 20, 30, 40, 20, 50]
seen = {}
for num in numbers:
    if num in seen:
        print(num)
    else:
        seen[num] =1
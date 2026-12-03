numbers = [12, 45, 7, 89, 23, 16, 20, 31]
count_even = 0
count_odd = 0
for i in range(len(numbers)):
    if numbers[i] %2 == 0:
        count_even +=1
    else:
        count_odd +=1
print(count_odd)
print(count_even)
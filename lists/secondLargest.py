'''num = [10,25,8,40,15]
largest = num[0]
sec_large = float('-inf')
for i in num:
    if i > largest:
        sec_large = largest
        largest = i
    
    elif i > sec_large and i != largest:
        sec_large = i
print(sec_large)'''

# or

numbers = [10, 40, 20, 80, 60, 80]
largest = numbers[0]
sec_large = float('-inf')
for num in numbers:
    if num> largest:
        sec_large = largest
        largest = num
    elif num > sec_large and num !=largest:
        sec_large = num
print(sec_large)
'''list = [10,25,8,40,15]
print(len(list))
list.append(60)
print(list)
list.reverse()
list.remove(40)
print(list)'''


numbers = [10, 20, 10, 30, 20, 40, 50]
new = []
for num in numbers:
    if num not in new:
        new.append(num)

print(new)
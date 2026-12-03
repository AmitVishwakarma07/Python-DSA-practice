name = "Amit".lower()
target = "a".lower()
count = 0
for char in name:
    if char == target:
        count +=1
print(count)
num = [0, 1, 0, 3, 12, 0, 5]

pos = 0

for i in range(len(num)):
    if num[i] != 0:
        num[pos], num[i] = num[i], num[pos]
        pos += 1

print(num)
numbers = [2, 7, 11,8,1,15]
target = 9
for i in range(len(numbers)-1):
    for j in range(i+1,len(numbers)-1):
        if numbers[i]+numbers[j]==target:
            print(i, j ,end=" ")
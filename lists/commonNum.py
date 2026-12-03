list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]
count  = 0
for i in list1:
    for j in list2:
        if i == j:
            print(i,end=" ")
            count+= 1
print()
print(count,"\n")
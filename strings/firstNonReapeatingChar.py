s = "swiss"
dict = {}
for char in s:
    if char in dict:
        dict[char] +=1
    else:
        dict[char] = 1
for char in s:

    if dict[char] ==1:
        print(char)
        break
    
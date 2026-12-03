word = "Programming"
unique = ""
for char in word:
    if char not in unique:
        unique = unique+ char
print(unique)
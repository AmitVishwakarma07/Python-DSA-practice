s1 = "listen"
s2 = "silent"
Dict1 = {}
Dict2 = {}

for char in s1:
    if char in Dict1:
        Dict1[char]+=1
    else:
        Dict1[char] =1
    
for char in s2:
    if char in Dict2:
        Dict2[char]+=1
    else:
        Dict2[char] =1

if len(s1)!= len(s2):
    print("Not Anagram")
elif Dict1 == Dict2:
    print("Anagram")
else:
    print("No Anagram")

        
        

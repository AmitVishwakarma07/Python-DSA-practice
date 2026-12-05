'''word = input("Enter your word: ").lower()
word1 = ""
for i in range(len(word)-1,-1,-1):
    word1= word1 +word[i]
if word1 == word :
    print("palindrome")
else:
    print("not palindrome")'''


word = input(("Enter your Word: ")).lower()
left = 0
right = len(word)-1
is_palindrome = True
while left < right:
    if word[left] != word[right]:
        is_palindrome = False
    left +=1
    right -=1

if is_palindrome:
    print("palindrome")
else:
    print("No palindrome")
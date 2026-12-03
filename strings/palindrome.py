word = input("Enter your word: ").lower()
word1 = ""
for i in range(len(word)-1,-1,-1):
    word1= word1 +word[i]
if word1 == word :
    print("palindrome")
else:
    print("not palindrome")
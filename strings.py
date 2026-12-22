#reverse a string
str=input("enter a string:")
rev=""
for ch in str:
    rev=ch+rev
print(rev)    


#check given string is a palindrome or not
str=input("enter a string:")
rev=""
for ch in str:
    rev=ch+rev
if rev==str:
    print("palindrome")
else:
    print("not palindrome")        



str="python"
print(str[::-1])



#count no.of vowels and consonants
str=input("enter a string:")
vowels=0
consonants=0
for ch in str:
    if ch in "aeiouAEIOU":
        vowels+=1
    elif ch.isalpha():
        consonants+=1
print("no.of vowels:",vowels)
print("no of consonants:",consonants)          



#count no.of characters in a string
str=input("enter a string:")
char=0
for ch in str:
    char+=1
print(char)    



#count no.of words in a sentence
str="i like programming"
word=str.split()
words=0
for ch in word:
    words+=1
print(words)    











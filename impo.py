# str=input("enter a string:")
# rev=""
# for ch in str:
#     rev=ch+rev
# print(rev)    



# str=input("enter a string:")
# rev=""
# for ch in str:
#     rev=ch+rev
# print(rev)    
# if str==rev:
#     print("palindrome")
# else:
#     print("not a palindrome")    



# n=int(input("enter a number:"))
# fact=1
# for i in range(1,n+1):
#     fact=fact*i
# print("factorial",fact)    




# n=int(input("enter a number:"))
# a=0
# b=1
# for i in range(n):
#     print(a,end=" ")
#     c=a+b
#     a=b
#     b=c




# n=int(input("enter a number:"))
# for i in range(2,n):
#     if n%i==0:
#         print("not prime",i)
#         break
# else:
#     print("prime")          


# lst=list(map(int,input("enetr numbers:").split()))
# largest=lst[0]
# for i in lst:
#     if i>largest:
#         largest=i
# print(largest)        



# lst=list(map(int,input("enetr numbers:").split()))
# smallest=lst[0]
# for i in lst:
#     if i<smallest:
#         smallest=i
# print(smallest)



# lst=list(map(int,input("enter numbers:").split()))
# lst.sort()
# print(lst[-2])


# str=input("enter a string:")
# vowels=0
# consonants=0
# for ch in str:
#     if ch in "aeiouAEIOU":
#         vowels+=1
#     elif ch.isalpha():
#         consonants+=1
# print("vowels",vowels)
# print("consonants",consonants)




# l1=[1,2,3,4,5,1]
# dup=[]
# for i in l1:
#     if i not in dup:
#         dup.append(i)
# print(dup)        




# n=int(input("enter a number:"))
# count=0
# while n>0:
#     digit=n%10
#     count=count+digit
#     n=n//10
# print("sum",count)    




# a=4
# b=5
# a,b=b,a
# print("a=",a)
# print("b=",b)


# str1=input("enter first string:")
# str2=input("enter second string:")
# if sorted(str1)==sorted(str2):
#     print("anagram")
# else:
#     print("not a anagram")



# l1=[1,2,3,4,5]
# l2=[4,5,6,7,8]
# for i in l1:
#     if i in l2:
#         print(i)



# str=input("enter a string:")
# freq={}
# for ch in str:
#     if ch in freq:
#         freq[ch]+=1
#     else:
#         freq[ch]=1
# print(freq)            




# a=input("enter a string")
# b=input("enter b string")
# for ch in a:
#     if ch in b:
#         print("anagram")
#         break
# else:
#     print("not anagram")    



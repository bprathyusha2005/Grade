# name="prathyu"
# print("Hello")
# print("hello",name)



# a=int(input("enter a value:"))
# b=int(input("enter b value:"))
# print(a+b)



# def even(n):
#     if n%2==0:
#         return "even"
#     else:
#         return "odd"
# print(even(7))    


# def max(a,b):
#     if a>b:
#         return "a is greater"
#     else:
#         return "b is greater"
# print(max(5,10))    



# def swap(a,b):
#     a,b=b,a
#     print(a)
#     print(b)
# swap(2,3)    


# def leap(year):
#     if year % 4==0 and year % 100!=0 or year%400==0:
#         print("leap year")
#     else:
#         print("not a leap year")
# leap(2020)            


# def factorial(n):
#     fact=1
#     for i in range(1,n+1):
#         fact=fact*i
#     print(fact)
# factorial(5)    



# def fib(n):                           
#     a=0
#     b=1
#     for i in range(n):
#         print(a,end="")
#         a,b=b,a+b
# n=int(input("enter a number:"))
# fib(n)            



# def check_prime(n):
#     count=0
#     for i in range(1,n+1):
#         if n%i==0:
#             count+=1
#     if count==2:
#         print("prime")
#     else:
#         print("not a prime")
# check_prime(6)


# def is_rev(n):
#     rev=0
#     while n!=0:
#         digit=n%10
#         rev=rev*10+digit
#         n=n//10
#     print("reversed number:",rev)
# is_rev(12345)    




# def palindrome(n):
#     temp=n
#     rev=0
#     while n!=0:
#         digit=n%10
#         rev=rev*10+digit
#         n=n//10
#     if temp==rev:
#         print("palindrome")
#     else:
#         print("not a palindrome")
# palindrome(121)   



# n=int(input("enter a number:"))
# count=0
# while n!=0:
#     digit=n%10
#     count+=1
#     n=n//10
# print(count)    



# n=int(input("enter a number:"))
# sum=0
# while n>0:
#     digit=n%10
#     sum+=digit
#     n=n//10
# print(sum)



# n=int(input("enter a number:"))
# temp=n
# sum=0
# power=len(str(n))
# while n!=0:
#     digit=n%10
#     sum=sum+digit**power
#     n=n//10
# if temp==sum:
#     print("armstrong number")
# else:
#     print("not a armstrong number")       



# num=int(input("enter a number:"))
# temp=num
# count=0
# for i in range(1,num):
#     if num%i==0:
#         count+=i
# if count==temp:
#     print("perfect number")
# else:
#     print("not perfect number")    



# ch=input("enter a character:")
# vow="aeiouAEIOU"
# if ch in vow:
#     print("vowel")
# else:
#     print("consonant")





# ch=input("enter a character:")
# if ch.isdigit():
#     print("Digit")
# elif ch.isalpha():
#     print("alphabet")
# else:
#     print("special character")        




# num=float(input("enetr temparature in celsius"))
# f=(num*9/5)+32
# print("temparature in fahrenhit:",f)


# p=float(input("enetr p value:"))
# t=float(input("enetr t value:"))
# r=float(input("enetr r value:"))
# simple_interest=(p*t*r)/100
# print(simple_interest)




# p=float(input("enetr p value:"))
# t=float(input("enetr t value:"))
# r=float(input("enetr r value:"))
# amount=p*(1+r/100)**t
# ci=amount-p
# print("compund interest:",ci)
# print("total amount",amount)




# lst=list(map(int,input("enter numbers:").split()))
# largest=lst[0]
# for num in lst:
#     if num>largest:
#         largest=num
# print("largest number:",largest)




# lst=list(map(int,input("enter numbers:").split()))
# smallest=lst[0]
# for num in lst:
#     if num<smallest:
#         smallest=num
# print("smallest number:",smallest)



# lst=list(map(int,input("enter numbers").split()))
# s=sum(lst)
# print("sum",s)



# lst=list(map(int,input("enter numbers").split()))
# Avg=sum(lst)/len(lst)
# print("Average",Avg)



# lst=list(map(int,input("enter numbers:").split()))
# dup=[]
# for num in lst:
#     if num not in dup:
#         dup.append(num)
# print("list after removing duplicates",dup)        


# lst=list(map(int,input("enter numbers:").split()))
# lst.sort()
# print("sorted list",lst)


# lst=list(map(int,input("enter numbers:").split()))
# lst.reverse()
# print("reversed list",lst)


# tup=tuple(map(int,input("enter numbers:").split()))
# print("tuple",tup)
# print("starting element",tup[0])
# print("last element",tup[-1])


# a=set(map(int,input("enter a set:").split()))
# b=set(map(int,input("enter b set:").split()))
# print("union",a | b)
# print("intersection",a & b)
# print("Difference",a-b)




# d={"name":"prathyu","age":21}
# print("dictionary",d)
# print("name",d["name"])
# d["gender"]="male"
# d["name"]="praveen"
# print("updated dictionary",d)



# s=input("enter a sentence:")
# words=s.split()
# freq={}
# for word in words:
#     freq[word]=freq.get(word,0)+1
# print("word frequency",freq)    



# s=input("enter a string:")
# freq={}
# for ch in s:
#     freq[ch]=freq.get(ch,0)+1
# print("characters frequency",freq)  


# s=input("enter a string:")
# sub=input("enter a string:")
# if sub in s:
#     print("substring found")
# else:
#     print("substring not found")    


# s=input("enter a string:")
# print(s.upper())
# print(s.lower())
# print(len(s))
# print(s[:-1])
# print(len(s.split()))


# n=int(input("enter a number:"))
# squares=[i*i for i in range(1,n+1)]
# print("squares",squares)



# square=lambda x:x*x
# n=int(input("enter a number:"))
# print("square",square(n))




# lst=list(map(int,input("enter numbers:").split()))
# square=list(map(lambda x:x*x,lst))
# print(square)



# lst=list(map(int,input("enter numbers:").split()))
# even=list(map(lambda x:x%2==0,lst))
# print("even numbers",even)


# from functools import reduce
# lst=list(map(int,input("enter numbers:").split()))
# product=reduce(lambda x,y:x*y,lst)
# print("product of elements",product)



# with open("a.txt","r") as f:
#     data=f.read()
# with open("output.txt","w")as f:
#     f.write(data)
# print("file copied successfully")        




# with open("a.txt","r") as f:
#     lines=f.readlines()
#     print("total lines",len(lines))



# import os
# file=input("enter filename:")
# if os.path.exists(file):
#     print("file exists")
# else:
#     print("file not exist")    



# try:
#     a=int(input("enter a value:"))
#     b=int(input("enter b value:"))
#     print("result",a/b)
# except ZeroDivisionError:
#     print("cannot divide by zero")
# except ValueError:
#     print("invalid input")  




# from datetime import datetime
# year=int(input("enter birth year:"))
# current=datetime.now().year
# age=current-year
# print("your age is",age)



# import time
# n=int(input("enter time in seconds:"))
# while n>0:
#     print("time left:",n)
#     time.sleep(1)
#     n-=1
# print("time is up") 



# import random
# a=int(input("enter start value:"))
# b=int(input("enter end value:"))
# num=random.randint(a,b)
# print("random number",num)



# a=float(input("enter a value:"))
# b=float(input("enter b value:"))
# op=input("enter operation(=,-,*,/):")
# if op=='+':
#     print("result",a+b)
# if op=='-':
#     print("result",a-b)
# if op=='*':
#     print("result",a*b)
# if op=='/':
#     print("result",a/b)



# c=float(input("enter temparature in celsius:"))
# f=(c*9/5)+32
# print("temparature in fahrenhit",f)


# import random
# num=random.randint(1,100)
# guess=int(input("guess the number(1to 100):"))
# if guess==num:
#     print("congratulations!you guessed correctly")
# else:
#     print("your guess was wrong")    








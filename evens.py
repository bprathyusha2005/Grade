# num=int(input("enter a number:"))
# if num%2==0:
#     print("even")
# else:
#     print("odd")    


# num=int(input("enter a number:"))
# if num>=0:
#     print("positive")
# else:
#     print("negative")    

# a=int(input("enter a number:"))
# b=int(input("enter a number:"))
# c=int(input("enter a number:"))
# if a>b and a>c:
#     print("a is larger")
# elif b>a and b>c:
#     print("b is larger")
# else:
#     print("c is larger")        


# a=5
# b=6
# a,b=b,a
# print(a)
# print(b)

# a=5
# b=6
# temp=a
# a=b
# b=temp
# print(a)
# print(b)



# num=1234
# rev=0
# while num>0:
#     digit=num%10
#     rev=rev*10+digit
#     num=num//10
# print("reversed number=",rev)    



# num=1234
# count=0
# while num>0:
#     digit=num%10
#     count=count+digit
#     num=num//10
# print("count:",count)   


# num=123456
# count=0
# while num>0:
#     digit=num%10
#     count=count+1
#     num=num//10
# print("count:",count)



# num=1234
# rev=0
# while num>0:
#     digit=num%10
#     rev=rev*10+digit
#     num=num//10
#     print(rev)    
# if rev==num:
#     print("palindrome")
# else:
#     print("not palindrome")    


# num=int(input("enter a number:"))
# count=0
# for i in range(1,num+1):
#     if num%i==0:
#         count+=1
# print(count)
# if count==2:
#     print("prime")
# else:
#     print("not prime")            


# for num in range(1,51):
#     count=0
# for i in range(1,num+1):
#     if num%i==0:
#         count+=1
# print(count)
# if count==2:
#     print(num)


# num=int(input("enter a number:"))
# fact=1
# for i in range(1,num+1):
#     fact*=i
# print(fact)    


# n=6
# a=0
# b=1
# count=0
# while count<n:
#     print(a,end="  ")
#     c=a+b
#     a=b
#     b=c
#     count+=1

# num=153
# temp=num
# total=0
# power=len(str(num))
# while num>0:
#     digit=num%10
#     total=total+digit ** power
#     num=num//10
# if temp==total:
#     print("Armstrong number")
# else:
#     print("not a armstrong number")        


# name="manee"
# rev=" "
# for ch in name:
#     rev=ch+rev
# print(rev)    

# name="madam"
# rev=""
# for ch in name:
#     rev=ch+rev
#     print(rev)  
# if name==rev:
#     print("palindrome")
# else:
#     print("not palindrome")   

# name="prathyu"
# vowels=0
# consonants=0
# for ch in name:
#     if ch in "aeiouAEIOU":
#         vowels+=1
#     else:
#         consonants+=1
# print("vowels:",vowels)
# print("consonants:",consonants)


# text="python p"
# result=""
# for ch in text:
#     if ch not in result:
#         result+=ch
# print(result)      


# a="silent"
# b="listenv"
# if sorted(a)==sorted(b):
#     print("anagram")
# else:
#     print("not anagram")    


# numbers=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
# largest=numbers[0]
# for i in numbers:
#     if i>largest:
#         largest=i
# print(largest)  


# numbers=[10,20,30,50,40]
# numbers.sort()
# print(numbers[3])

# number=[1,2,2,3,4,4,5]
# result=[]
# for i in number:
#     if i not in result:
#         result.append(i)
# print(result)        


# a=[1,2,3,4]
# count=0
# for i in a:
#     count+=i
# print("sum",count)    


# a=[1,2,3,4]
# b=[1,5,3,4]
# for i in a:
#     if i in b:
#         print(i,end=" ")

# x=[1,2,4,5]
# n=5
# total=n*(n+1)//2
# missing=total-sum(x)
# print(missing)


# text="python is simple python is easy"
# words=text.split()
# frequence={}
# for ch in words:
#     if ch in frequence:
#         frequence[ch]+=1
#     else:
#         frequence[ch]=1
# print(frequence)          


# student={"ram":80,"sita":95,"manee":90}
# result=max(student,key=student.get)
# print(result)
    

# def factorial(n):
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#     return fact
# result=factorial(5)
# print(result)    


# def prime(n):
#     count=0
#     for i in range(1,n+1):
#         if n%i==0:
#             count+=1
#     if count==2:
#         return "prime"
#     else:
#         return "not prime"
# print(prime(6))            


# def sum_digits(n):
#     sum=0
#     while n>0:
#         digit=n%10
#         sum=sum+digit
#         n=n//10
#     return sum
# print(sum_digits(1234))    


# def reverse_number(n):
#     rev=0
#     while n>0:
#         digit=n%10
#         rev=rev*10+digit
#         n=n//10
#     return rev
# print(reverse_number(123))   


# n=int(input("enter a number:"))
# count=0
# for i in range(1,n+1):
#     if n%i==0:
#         count+=1
# if count==2:
#     print("prime")
# else:
#     print("not prime")      


# n=5
# fact=1
# for i in range(1,n+1):
#     fact*=i
# print(fact)    
 

num=int(input("enter a number:"))
rev=0
while num>0:
    digit=num%10
    rev=rev*10+digit
    num=num//10
print(rev)    

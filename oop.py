#POLYMORPHISM

# class Animal:
#     def sound(self):
#         print("Animal make a sound")
# class Dog(Animal):
#     print("dog makes bow")
# class Cat(Animal):
#     print("cat makes sound as meow")
# class Cow(Animal):
#     print("cow makes a sound as amba")
# a=Dog()
# b=Cat()
# c=Cow()
# a.sound()
# b.sound()
# c.sound()

# class calculator:
#     def add(self,a,b,c=0):
#         return a+b+c
# d=calculator()
# print(d.add(10,20,30))
# print(d.add(1,2))                    


# class calculator:
#     def mul(self,a,b,c=0):
#         return a*b*c
# d=calculator()
# print(d.mul(10,20,30))
# print(d.mul(1,2))


# class Student:
#     def __init__(self,marks1):
#         self.marks1=marks1
#     def __add__(self,marks2):
#         return self.marks1+marks2.marks1
# s1=Student(2)
# s2=Student(3)
# print(s1+s2)





# class Bank:
#     def __init__(self,balance=1000):
#         self.__balance=balance
#     def deposit(self,amount):
#         self.__balance+=amount
#         print("Deposited:,amount")
#     def display(self):
#         print("balance:",self.__balance)
# b=Bank()
# b.deposit(500)
# b.display()  





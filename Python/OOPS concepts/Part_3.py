"""
# POLYMORPHISM
#POLY means many MORPH means forms .
#Overloading - 3 types
# 1. Operator Overloading
# 2. Method Overloading
# 3. Constructor Overloading

# 1. Operator Overloading

s1= "Hello ! "
s2= "Vikas"
x=10
y=20

#Same operator behaving differently based on the argument type .
# eg : 1
print(s1+s2) #Concatenation
print(x+y)   #Addition

# eg : 2
print(s1*x)  #Repeatition
print(x*y)   #Multiplication

## eg : 3
class Book:
    def __init__(self,pages):
        self.pages=pages

    def __add__(self,other):
        return Book(self.pages+other.pages)

b1=Book(1000)
b2=Book(2000)
# print(b1+b2) ==> we will get error
print(Book.__add__(b1,b2))

# eg : 4
class employee:
    def __init__(self,name,age,salary):
        self.name=name
        self.age=age
        self.salary=salary

    def __mul__(self,other):
        return self.salary*other.days

class Timesheet:
    def __init__(self,name,days):
        self.name=name
        self.days=days

e=employee("Vikas",32,3500)
t=Timesheet("Vikas",20)
print("Mothly salary is : ",e*t)

# 2. Method Overloading

If 2 or 3 methods having same name but different type of
arguments , those methods are called Overloaded methods.

But Python does not support method Overloading .

If we are trying to declare multiple methods with the same
name and different number of arguments , then Python will
consider only the last method .


class test:
    def m1(self):
        print("No argument method")

    def m1(self,a):
        print("one argument method")

    def m1(self,a,b):
        print("two argument method")

t=test()
# t.m1()    ==> We will get error
# t.m1(10)  ==> We will get error
t.m1(20,30)

"""
# we can handle in a different way but it is used very rarely

class test:
    def sum(self,a=None,b=None,c=None):
        if a!=None and b!=None and c!=None:
            print("Sum is : ",a+b+c)
        elif a!=None and b!=None:
            print("Sum is : ",a+b)
        else:
            print("Enter 2 to 3 arguments")

t1=test()
t2=test(10,20)
# 3. Constructor Overloading

# class demo:
#     def __init__(self):
#         print("No argument constructor")
#
#     def __init_(self,a):
#         self.a=a
#
#     def __init__(self,a,b):
#         self.a=a
#         self.b=b
#
# #t=demo()   ==> We will get error
# #t=demo(10) ==> We will get error
# t=demo(20,30)

# we can handle in a different way but it is used very rarely
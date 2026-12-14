"""
What is class ?
Class is nothing but a blueprint or plan to create an object .
In python Everything is treated as an object .
To create an object we need some model /plan or blue print which is
nothing but class

Syntax :

class <class_name>:
    methods/functions:  (Actions /behaviours)
    variables:  (properties/attributes) of an object

What is an Object ?

Physical existance of a class is called as an Object.

Syntax for creating an object :
<ref_variable> = <class_name>()

ref_variable is a varibale used to refer the variable is called ref_variable

class student:
    '''This is a class belongs to student object creation''' #Documented string

s=student
print(s.__doc__)

help(student)

What is self varibale ?

Self is a default variable , which always points to the current object.
It is similar to this keyword in JAVA

By using self keyword , we can access instance variable and instance methods.

Note:

1. self should be the first parameter inside a constructor.
2. self should be the first parameter inside the instance method.

What is Constructor ?
1. Special method
2. name should be always __init__(self)
3. It will get executed automatically at the time of object creation.
4. Main purpose is to declare and initialize instance variables.
5. constructor will be executed only once per object.
6. It will take atleast one argument i.e. self.
7. Constructor is optional and if we are not providing any constructor , python will provide a default constructor.

Variables :  3 types
1. Instance Variables
2. Static Variables
3. Method Variables

What is Instance Variable ?

If the value of variable is varying from object to object then such type of variables are called
instance variables.

For every object a seperate copy of instance variables will be created .

Where can we declare instance variable ?

1. Inside constructor using self keyword.
2. Inside the instance method using self keyword.
3. Outside the class using object reference variable.

What is Static Variable ?

If the value of variable is not varying from object to object then such type of variables we have
to declare inside the class directly but outside of any methods are called Static Variables .

For the entire class , only one copy of static variables will be created and will be shared across
all the objects of the class .

We can access the static variables either by using the class name or using object reference variable
but it is recommended to use classname .

eg: <class_name>.<var_name>

class student:
    x=12345
    def __init__(self,name,marks,rollno): #Constructor
        self.name=name                    #Instance/Object variables
        self.marks=marks
        self.rollno=rollno

    def m1(self):
        self.c=200
        Student.E=877

    def talk(self):                       #Instance/Object method
        print("Hello I am : ",self.name)
        print("My rollno is : ",self.rollno)
        print("I have obtained ",self.marks," marks.")
        self.m1()

    @classmethod
    def m1(cls):
        cls.B=788

    @staticmethod
    def m2():
        student.C=899

#Creating an object
S1=student("Vikas Vidupalapati",89,65)
S1.talk()
print("+++++++++++++++++++++++++++++++++++++++++++++++++")
S2=student("Lavanya Vikas",89,66)
S2.talk()
student.D=988

#Static variables
print("+++++++++++ Static Variables of class student+++++++++++++")
print(student.x)
print(S1.x)
print(S2.x)

#How we can change static variables value

We can change the value of the static variable by using classname .


class test:
    a=10
    b=100

    def m1(self):
        self.a=20
        print(test.b,id(test.a))
        test.b=444

t1=test()
t1.m1()

print(test.a,id(test.a))
print(t1.a,id(t1.a))
print(test.b,id(test.b))

#Methods : Instance methods , Class methods , Static Methods
#Instnace Methods :
# Setter and Getter Methods
# Setter method is used to set the values to the instance variables
# Getter method is used to get the values of the Instance variable .

#Syntax for Setter emthod :
def setVariable(self,variable):
    self.variable=variable

#Syntax for Getter emthod :
def getVariable(self):
    return self.variable

class employee:
    x=10

    def setName(self,name):
        self.name=name

    def getName(self):
        return self.name

    def setEmail(self, Email):
        self.Email = Email

    def getEmail(self):
        return self.Email

    def setPassword(self, Password):
        self.Password = Password

    def getPassword(self):
        return self.Password

n=int(input("Enter no. of employee : "))

for i in range(n):
    emp=employee()
    emp.setName(input("Enter Name : "))
    emp.setEmail(input("Enter Email : "))
    emp.setPassword(input("Enter Password : "))
    print("***************************************************")
    print(emp.getName())
    print(emp.getEmail())
    print(emp.getPassword())
    print("***************************************************")

Class Methods :

Inside this method , if we are using only the class variables (i.e. static variables), then such type of methods are called Class Methods .

We can declare a class method explicitly by using a @classmethod decorator.

Whenever we are declaring a class method we should provide cls as a default variable .

We can call the class method by using a class name or object reference variable .



class test:
    count = 0
    def __init__(self):
        test.count+=1

    @classmethod
    def no_of_obj(cls):
        print("The number of objects created are : ",cls.count)

t1=test()
t2=test()
t3=test()
t4=test()
t5=test()
test.no_of_obj()

#Static Methods :

In general , these methods we call it as utility methods .

Inside these methods , we won't use any instance or class variables .

Here , we will not provide self or cls argument at the time of declaration .

We can declare a static method explicitly by using a @staticmethod decorator .

We can access the static methods using class_name or object reference variable .
"""
import time


#Inner class : Passing members of one class inside another class .
#
# class employee:
#     def __init__(self,e_name,e_no,e_salary):
#         self.e_name=e_name
#         self.e_no=e_no
#         self.e_salary=e_salary
#
#     def display(self):
#         print("Employee name : ",self.e_name)
#         print("Employee number : ",self.e_no)
#         print("Employee salary : ",self.e_salary)
#
# class test:
#     def modify(emp):
#         emp.e_salary=emp.e_salary+9000
#         emp.display()
#
# e=employee("Vikas",552039,90000)
# e.display()
# test.modify(e)

#inner class
#sometimes we need to declare class inside another class

# class University:
#     def __init__(self):
#         print("This is University Object creation")
#
#     class College:
#         def __init__(self):
#             print("This is College Object creation")
#
#         class Department:
#             def __init__(self):
#                 print("This is Department Object creation")
#
#             def m1(self):
#                 print("This is m1 method of department class")
#
# #Approach-1
# u=University()
# c=u.College()
# d=c.Department()
#
# #Approach-2
# University().College().Department().m1()

#Destructor

#Example-1
# class test:
#     def __init__(self):
#         print("This is test Object creation")
#
#     def __del__(self):
#         print("Full fill last wish and perform cleanup activity.")
#
# t1=test()
# t1=None
# time.sleep(5)
# print("End of application")

#example-2
# class test:
#     def __init__(self):
#         print("This is test Object creation and constructor execution")
#
#     def __del__(self):
#         print("This is onject deletion and destructor execution")
#
# list=[test(),test(),test(),test()]
# del list
# time.sleep(5)
# print("End of application")

#WAP to find the number of references of an object
import sys
class demo:
    pass

t1=demo()
t2=t1
t3=t1
t4=t1
t5=t1
print(sys.getrefcount(t1))

#When we look at the program , we see 5 reference variables which are visible (t1 to t5)
#but the output shows 6 which means in python every object internally maintains a default reference variable as self


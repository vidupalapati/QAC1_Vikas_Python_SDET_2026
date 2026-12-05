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
"""
class student:
    x=12345
    def __init__(self,name,marks,rollno): #Constructor
        self.name=name                    #Instance/Object variables
        self.marks=marks
        self.rollno=rollno

    def talk(self):                       #Instance/Object method
        print("Hello I am : ",self.name)
        print("My rollno is : ",self.rollno)
        print("I have obtained ",self.marks," marks.")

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

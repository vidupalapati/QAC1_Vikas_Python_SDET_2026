"""
Inheritance
IS-A relationship vs HAS=A relationship
MRO
super()

#HAS-A relationship - also called as composition

class Engine:
    stroke=2
    def __init__(self):
        self.b=4

    def m1(self):
        print("Engine specific functionality")

class car:
    def __init__(self):
        self.engine=Engine()

    def m2(self):
        print("car is using Engine specific functionality")
        print(self.engine.stroke)
        print(self.engine.b)
        self.engine.m1()
        print(Engine.stroke)

c=car()
c.m2()

#IS-A relationship

class parent:
    house=10
    def __init__(self):
        self.land=10
        self.gold=100

    def m1(self):
        print("Parent class instance method")

    @classmethod
    def m2(cls):
        print("Parent class class method")

    @staticmethod
    def m3():
        print("Parent class static method")

class Child(parent):
    parent.house=20

    def m1(self):
        print("Child class instance method")

child = Child()
print(Child.house)
print(child.land)
print(child.gold)
child.m1()
child.m2()
child.m3()

#IS-A relationship vs HAS-A relationship

class car:
    def __init__(self,name,model,color):
        self.name=name
        self.model=model
        self.color=color

    def getInfo(self):
        print("Car name :{} /n Model : {} /n Color : {}"
        .format(self.name,self.model,self.color))

class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def eatDrink(self):
        print("Eat idly vada and drink water ")

class Employee(person):
    def __init__(self,name,age,e_num,e_sal,car):
        super().__init__(name,age)
        self.e_num=e_num
        self.e_sal=e_sal
        self.car=car


    def work(self):
        print("working as a software engineer")

    def empInfo(self):
        print("Employee Name : ",self.name)
        print("Employee Age : ",self.age)
        print("Employee Salary : ",self.e_sal)
        print("Employee number : ",self.e_num)
        print("++++++ Employee Car Details +++++++")
        self.car.getInfo()

c=car("Alto",2026,"Red")
e=Employee("Bunty",48,552039,60000,c)
e.work()
e.eatDrink()
e.empInfo()

#Ty[pes of Inhetitance

#1. Single inheritance : The concept of inheriting the properties from once
    class to another class is known as single inheritance.

class P:
    def m1(self):
        print("Parent class method")

class C(P):
    def m2(self):
        print("Child class method")

c=C()
c.m1()
c.m2()

#2. Multilevel Inheritance : The concept of inheriting the properties from
    multiple classes to single class with the concept of one after another.

class P:
    def m1(self):
        print("Parent class method")

class C(P):
    def m2(self):
        print("Child class method")

class GC(C):
    def m3(self):
       print("Grand Child class method")

c=GC()
c.m1()
c.m2()
c.m3()

#Hierarchical Inheritance : The concept of inheriting properties from one class
into multiple classes which are present in the same level is known as
hierarchical Inheritance .

class P:
    def m1(self):
        print("Parent class method")

class C1(P):
    def m2(self):
        print("Child 1 class method")

class C2(P):
    def m3(self):
       print("Child 2 class method")

c=C1()
c.m1()
c.m2()
c1=C2()
c1.m1()
c1.m3()

#Multiple Inheritance : The concept of inheriting the properties from multiple
classes into single class at a time is known as Multiple Inheritance .

class P1:
    def m1(self):
        print("Parent 1 class method")

class P2:
    def m2(self):
        print("Parent 2 class method")

class C(P1,P2):
    def m3(self):
       print("Child class method")

c=C()
c.m1()
c.m2()
c.m3()

#Hybrid Inheritance : It is a combination of Single , Multi-level , Hierarchical
Multiple Inheritance is known as Hybrid Inheritance .

#Method Resolution Order (MRO) :
#Formula ==> MRO(X) = X+merge(MRO(p1),MRO(p2)......MRO(pn))

class A: pass
class B(A): pass
class C(A): pass
class D(B,C): pass

print(A.mro())
print(B.mro())
print(C.mro())
print(D.mro())

#super() Method : 	super() is a built-in method which is used to call super
class constructors , variables and methods from the child class .

"""
class parent:
    def __init__(self):
        print("Parent constructor")

    def m1(self):
        print("Parent class instance method")

    @classmethod
    def m2(cls):
        print("Parent class class method")

    @staticmethod
    def m3():
        print("Parent class static method")

class child(parent):

    # How to call super class members in child class constructor ?
    def __init__(self):
        super().__init__()
        super().m1()
        super().m2()
        super().m3()

    # How to call super class members in child class Instance method ?
    def m1(self):
        super().__init__()
        super().m1()
        super().m2()
        super().m3()

    # From child class class method we cannot access parent class instance
    # methods and constructor by using the super() directly (Indirectly it is
    # possible .

    @classmethod
    def m2(cls):
        #super().__init__()
        #super().m1()
        #Indirectly we can call above commented methods and constructor
        super(child,cls).__init__(cls)
        super(child,cls).m1(cls)
        super().m2()
        super().m3()

    # From child class static method we are not allowed to use super() method
    # directly but it is possible in special way .

    @staticmethod
    def m3():
        # super().__init__() ==> INVALID
        # super().m1() ==> INVALID
        # super().m2() ==> INVALID
        # super().m3() ==> INVALID
        super(child,child).__init__(child)
        super(child,child).m1(child)
        super(child,child).m2()
        super(child,child).m3()

print("***************************************************")
C=child()
print("***************************************************")
C.m1()
print("***************************************************")
C.m2()
print("***************************************************")
C.m3()
print("***************************************************")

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
"""
class car:
    def __init__(self,name,model,color):
        self.name=name
        self.model=model
        self.color=color

    def getInfo(self):
        print("Car name :{} /n Model : {} /n Color : {}".format(self.name,self.model,self.color))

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





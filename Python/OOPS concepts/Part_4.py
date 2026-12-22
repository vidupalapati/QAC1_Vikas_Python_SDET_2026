#Interface
"""
from abc import ABC, abstractmethod


class DBInterface(ABC):
    @abstractmethod
    def connect(self):
        pass
    @abstractmethod
    def disconnect(self):
        pass

class Oracle(DBInterface):
    def connect(self):
        print("Connecting to Oracle database")

    def disconnect(self):
        print("Disconnecting from Oracle database")

db= Oracle()
db.connect()
db.disconnect()

class MySQL(DBInterface):
    def connect(self):
        print("Connecting to MySQL database")

    def disconnect(self):
        print("Disconnecting from MySQL database")

dbName=input("Enter the database name: ")
classname=globals()[dbName]
x=classname()
x.connect()
x.disconnect()

#Encapsulation :

#Access Specifiers : Public , Protected , Private

class Bank_Account:
    def __init__(self):
        self.__balance=10000

    def deposit(self,amount):
        self.__balance+=amount

    def get_balance(self):
        return self.__balance

account=Bank_Account()
account.deposit(5000)
print(account.get_balance())

#Access Specifiers : Public , Protected , Private
class login:
    def __init__(self):
        self.username="Test_User"
        self.__password="Test@123"
        self._environment="Quality"

login=login()
print(login.username)
print(login.__password)
print(login._environment)
"""

#Array

#It is a collection of Data , In python we do not have specific concept of
# Array but we can achieve using List datatype .

#Another way we can achieve it is using NumPy Arrays ,which is a part of
# NumPy Module .

import numpy as np
a=np.array([1,2,3,4,5])
print(a,type(a))




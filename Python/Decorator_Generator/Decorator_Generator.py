# Decorator_Generator
#
# def decorator(func):
#     def inner(name):
#         if name == "Vikas":
#             print("Hello ! ", name,"Bad Morning !!!")
#     return inner
#
#
# @decorator
# def wish(name):
#     print("Hello !", name," Good Morning !!!!!!")
#
# wish("Vikas")

#Realtime application in automation
def decorator(func):
    def wrapper():
        print("Test Execution started")
        func()
        print("Test Execution finished")
    return wrapper

@decorator
def login():
    print("Logging in .....")

@decorator
def logout():
    print("Logging out .....")

login()
logout()

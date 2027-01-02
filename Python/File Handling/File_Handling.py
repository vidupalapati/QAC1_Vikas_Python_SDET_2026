#Text files

#Binary Files

#Excel files

#Creating a new file
#file=open("test.txt","x")

#Opening a file - Properties of file object
# file=open("test.txt","r")
# print(file.name)
# print(file.mode)
# print(file.readable())
# print(file.writable())
# print(file.closed)
# file.close()
# print(file.closed)

#Write data to the file
# file=open("test.txt","w")
# file.write("Hello World")
# file.write("Hello\n")
# file.write("Hello\n")
# file.write("Hello\n")
# file.write("Hello\n")
#
# l=['Vikas \n','Lavanya \n','Sathya','Bhuvana','Nandan']
# file.writelines(l)
#
# file.close()
# print("Writing finished")

#Read data from a file
# file=open("test.txt","r")
# print(file.read())
# file.close()

#Read lines
# file=open("test.txt","r")
# lines=file.readlines()
# for line in lines:
#     print(line,end='')
# print(file.closed)
# file.close()

# With statement - automatically closes the file
# with open("test.txt",'w') as file:
#     file.write("Hello World\n")
#     file.write("Hello World\n")
#     file.write("Hello World\n")
#     print("Is File closed : ",file.closed)
# print("Is File closed : ",file.closed)

#WAP to read real image file and write a new image file
# file=open("C:\\Users\\Vikas Vidupalapati\\Downloads\\Python.jpg",'rb')
# img=open("Python_new.png","wb")
# bytes=file.read()
# img.write(bytes)
# file.close()

#seek() and tell()

# with open ("test.txt","r+") as file:
#     text=file.read()
#     print(text)
#     print("The current position of cursor is : ",file.tell())
#     file.seek(10)
#     print("The current position of cursor is : ",file.tell())
#     file.write("GEMS .... !!!")
#     file.seek(0)
#     text=file.read()
#     print("Data after modification")
#     print(text)

#Program to check whether the given file exists or not and if present
# print the content

# import os,sys
# fname=input("Enter file name: ")
# if os.path.isfile(fname):
#     print(fname," File Exists")
#     f=open(fname,"r")
# else:
#     print(fname," File Does Not Exist")
#     sys.exit(0)
#
# print("The content of file is : ")
# data=f.read()
# print(data)
# f.close()

#CSV file handling
# CSV ==> Comma Seperated Values

import csv

#write data to the csv file
# with open("employees.csv","w",newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["Name","Age","Salary"])
#     num=int(input("Enter a number of employees : "))
#     for i in range(num):
#         e_name=input("Enter Employee Name : ")
#         e_age=int(input("Enter Employee Age : "))
#         e_salary=int(input("Enter Employee Salary : "))
#         writer.writerow([e_name,e_age,e_salary])
#
# print("Total employee data written to the csv file successfully")
# file.close()

#Read csv file
# file=open("employees.csv","r")
# reader = csv.reader(file)
# data = list(reader)
# print(data)
# for line in data:
#     for word in line:
#         print(word,"\t\t\t",end=" ")
#     print()







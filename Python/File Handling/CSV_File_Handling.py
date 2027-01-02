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


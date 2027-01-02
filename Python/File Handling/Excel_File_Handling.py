import openpyxl
from openpyxl import Workbook
#
# wb = Workbook()
#
# # grab the active sheet
# sheet=wb.active
#
# c1=sheet.cell(row=1,column=1)
#
# #writing values to the cells
# c1.value="Hello"
#
# c2=sheet.cell(row=1,column=2)
# c2.value="Vikas"
#
# sheet.cell(row=4,column=4).value="Good Morning"
#
# #Save the file
# wb.save("test.xlsx")

#Program 2
file="D:\\QAC1_Vikas_Python_SDET_2026\\Python\\File Handling\\Test_Data.xlsx"
workbook = openpyxl.load_workbook(file)
sheet=workbook['Sheet1']

#write all the rows and columns of excel sheet
for row in range(1,11):
    for column in range(1,11):
        sheet.cell(row=row,column=column).value="Vikas Vidupalapati"

workbook.save(file)

#To print number of rows
rows=sheet.max_row
print(rows)

#To print number of columns
columns=sheet.max_column
print(columns)

for row in range(1,rows+1):
    for column in range(1,columns+1):
        print(sheet.cell(row=row,column=column).value,end=" ")
    print()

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
file=open("C:\\Users\\Vikas Vidupalapati\\Downloads\\Python.jpg",'rb')
img=open("Python_new.png","wb")
bytes=file.read()
img.write(bytes)
file.close()
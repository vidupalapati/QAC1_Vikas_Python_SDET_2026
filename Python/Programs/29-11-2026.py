# If condition Programs
"""
# Program 1
# Number is greater than given number using if -else
i=100
if 10>i:
   print("10 is greater than ",i)
else:
   print("10 is less than ",i)


#Program 2
name=input("Enter your name: ")
if name=="Vilas":
   print("Hello Vilas , Good Morning!!!")
print("Who are you")


#Programs 3
name="QACircle"
name1=input("Enter your name: ")
if name==name1:
   print("Hello ",name ," Good Morning!!!")
else:
   print("Hello Guest Good Morning!!!")




#Program 4
brand=input("Enter your favorite brand: ")
if brand=="H&M":
   print("H&M , is Good brand but not sure about duriability!!!")
elif brand=="Puma":
   print("Puma is Good brand ")
elif brand=="Nike":
   print("Nike is Good brand ")
elif brand=="Levi’s":
   print("Levi’s is Good brand ")
elif brand=="Allen Solly":
   print("Allen Solly is Good brand ")
elif brand=="Van Heusen":
   print("Van Heusen is Good brand ")
elif brand=="Biba":
   print("Biba is Good brand ")
else:
   print("We don't have other brands apart from the above listed")




#Program 5 ==>Get me bigger number from given numbers
n1=120
n2=420
n3=620


if n1>n2 and n1>n3:
   print(n1," is greater than ",n2," and ",n3)
elif n2>n3:
   print(n2," is greater than ",n3," and ",n1)
else:
   print(n3," is greater than ",n1," and ",n2)




#Program 6 ==>Get me smaller number from given numbers
n1=120
n2=420
n3=620


if n1<n2 and n1<n3:
   print(n1," is smaller than ",n2," and ",n3)
elif n2<n3:
   print(n2," is smaller than ",n3," and ",n1)
else:
   print(n3," is smaller than ",n1," and ",n2)


"""

"""
#Program 7
#Write a program to Print Characters present in the given string
s="QACircle Software Training Academy"
for c in s:
   print(c)




#Program 8
#Write a program to Print Characters present in the given string both +ve and -ve Indexes
s="QACircle Software Training Academy"
l=len(s)
print(l)
i=0
for c in s:
   print("The Character",c,"Present at the +ve Index is",i,"the -ve index is",i-l)
   i=i+1


#Program 9
#Write a program to Print Characters present in the given string both +ve and -ve Indexes
s="Ashritha"
l=len(s)
print(l)
i=0
for c in s:
   print("The Character",c,"Present at the +ve Index is",i,"the -ve index is",i-l)
   i=i+1


#Program 10:
#WAP to print number from 0 to 10
for x in range(0,11):
   print(x)


#Program 11:
#WAP to print ODD numbers from the given range
for x in range(1,20):
   if x%2!=0:
       print(x)


#Program 12:
#WAP to print Even numbers from the given range
for x in range(1,20):
   if x%2==0:
       print(x)




#Program 13:
#WAP to print numbers in descending Order:
for x in range(20,1,-2):
   print(x)




#Program 14:
#WAP to get sum of list value
l=[100,200,300,400,500]
sum=0
for x in l:
   sum=sum+x
print(sum)




#Program 15:
#WAP using eval() function to get sum of list value
l=eval(input("Enter a list: "))
print(l,type(l))
sum=0
for x in l:
   sum=sum+x
print(sum)


#Program 16:
#WAP using eval() function to get sum of tuple value
l=eval(input("Enter a list: "))
print(l,type(l))
sum=0
for x in l:
   sum=sum+x
print(sum)




#Program 17:
#WAP to print dictionary Objects using loop
d1={'x':1,'y':2,'z':3,'a':4,'b':5,'c':6,'d':7}
print(len(d1))
#Approach 1
for i in d1:
   print(i,"==",d1[i])
#Approach 2
for x,y in d1.items():
   print(x,"==",y)




#Program 18:
#WAP to print dictionary values
d1={'x':1,'y':2,'z':3,'a':4,'b':5,'c':6,'d':7}
#Approach 1
print(d1.values())


#Approach 2
for i in d1.values():
   print(i)




#Program 19:
#WAP to print dictionary keys
d1={'x':1,'y':2,'z':3,'a':4,'b':5,'c':6,'d':7}
#Approach 1
print(d1.keys())


#Approach 2
for i in d1.keys():
   print(i)




#Program 20: WAP look inside another loop using row and column
for i in range(1,11):
   for j in range(1,11):
       print(i,j,end='                       ')
   print()




#Program 21: Accessing Tuple inside Tuple
t=(1,2),(3,4),(5,6)
for x in t:
   print(x)


print(len(t))
print(t[0][0])
print(t[1][1])


#Program 22: Accessing List inside List
l1=[1,2,3,[4,5,6,[11,12,13,[16,17,18,[78]]]]]
print(l1[3][3][3][3])
print(l1[3][3][3][3][0])
print(l1[3][3][1])


#Program 23: Accessing List inside tuple
l1=[1,2,3,[4,5,6,[11,12,13,[16,17,18,(78,79,80,(91,92,93))]]]]
print(l1[3][3][3][3][3])
print(l1[3][3][3][3][3][2])




#Program 24:
#Using while Loop print QACircle Training Academy 5 times
i=0
while i<5:
   print("QACircle Training Academy")
   i=i+1


#Program 25:
#Using while Loop print sum of numbers
num=input("Enter a numbers: ")
sum=0
i=1
while i<=int(num):
   sum=sum+i
   i=i+1
print(sum)
"""
from multiprocessing.reduction import duplicate

# Program 26:
# WAP using * to display right angle triangle
# n=int(input("Enter a number of rows: "))
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print("*",end='')
#     print()


# Program 27:
# Check whether a number is Prime or Not.  1 & itself
# Ex : 2,3,5,7,11,13
# 4 is not a prime number because it can be divided by 1,2,4


# num=int(input("Enter a number: "))
# if num<=1:
#     print("Not a prime number")
# else:
#     is_prime=True
#
#     for i in range(2,num):
#         if num%i==0:
#             is_prime=False
#             break
#     if is_prime:
#         print("Prime number")
#     else:
#         print("Not a prime number")


# Program 28:
# Check whether a year is a Leap Year.


# Normal Year =365
#
# Leap Year = 366 ==> In February we see day 29 instead of 28
#
# 2024 , 2028 ,2032,2000
#
# 2026 ,2027 ,2029,2030,2031, 1900
#
# 400==0
#
# 100==0   2024%100 ====0  ===> 2024%4==0 , 1300, 1400
#
# 4==0
# year=1400
# #Case 1
# if year%400==0:
#     print("Leap Year")
# elif year%100==0:
#     print("Not a leap year")
# elif year%4==0:
#     print("Leap Year")
#
# else:
#     print("Not a leap year")
#
# #Case 2
# if (year%400==0) or (year%4==0) and (year%100!=0):
#     print("Leap Year")
# else:
#     print("Not a leap year")


# Program 29:
# Find the Factorial of a Number.
# #5!= 5*4*3*2*1
# n=5
# factorial=1
#
# for i in range(1,n+1):
#     factorial=factorial*i
#
# print("Factorial of 5 is ",factorial)


# Program 30:
# Generate the Fibonacci Series.
# 0 ,  1,  1,  2  , 3   ,5  , 8   ,13     ,21  ,34
# n=int(input("Enter a number: "))
# a=0
# b=1
# for i in range(n):
#     print(a,end=" ")
#     a ,b =b, a+b


# Program 31:
# Reverse a String.


# #case 1
# text=input("Enter a text: ")
# reverse_text=text[::-1]
# print("Reversed String :", reverse_text)


# case 2:
# text=input("Enter a text: ")
# reverse=""
# for char in text:
#     reverse=char + reverse
#
# print("Reversed String :", reverse)


# Program 32:
# Check whether a String is a Palindrome.
# madam ===> madam
# level ==> level
# radar ===> radar
# malayalam ===> malayalam


# text=input("Enter a text: ")
# reverse_text=text[::-1]
#
# if text==reverse_text:
#     print("Its a Palindrome")
# else:
#     print("Not a Palindrome")


# Program 33:
# Count the Occurrence of Characters in a String.
# text="pratap"
#
# count={}
#
# for char in text:
#     if char in count:
#         #count[char]+=1
#         count[char]=count[char]+1
#     else:
#         count[char]=1
#
# print(count)


# Program 34:
# Remove Duplicates from a List.
# l=[1,2,2,3,4,4,5]


# o/p= [1,2,3,4,5]


# unique=[]
#
# for x in l:
#     if x not in unique:
#         unique.append(x)
# print(unique)
#
# uniques_1=list(set(l))
# print(uniques_1)


# Program 35:
# Check whether a Number is an Armstrong Number.
"""153 ==> 1^3 + 5^3 + 3^3 ===>1+125+27 ==> 153


3 digit ==>153, 370, 371, 407
4 digit ==>1634, 8208, 9474


5 digit==>54748, 92727, 93084


An amrmstring is a number where the sum of each digit raised to the power of the number of digits
equal to the original number
"""
# n=93084
# number=int(input("Enter a number: "))
# digits=len(str(number))
# total=0
# temp=number
#
# while temp>0:
#
#     digit=temp%10
#     total=total+digit**digits
#
#     temp=temp//10
#
# if total ==number:
#     print("Its a armstrong number")
# else:
#     print("Not a armstrong number")


# Program 36:
# WAP to find duplicate test cases  # test_login
# tests =[
#     "test_login",
#     "test_logout",
#     "test_login",
#     "test_payment"
#         ]
#
# duplicates=[]
#
# for test in tests:
#     if tests.count(test) >1 and test not in duplicates:
#         duplicates.append(test)
#
# for test in duplicates:
#     print(test)


# Program 37:
# WAP to Move All Zeros to the end:
# numbers=[0,20,1,0,30,0,40,70,0]
# result=[]
#
# #First add non-zero Values
# for num in numbers:
#     if num!=0:
#         result.append(num)
#
# #add Zero Values
# for num in numbers:
#     if num==0:
#         result.append(num)
#
# print(result)


# Program 38:
# WAP to count Pass /Fail Result:
# results=["PASS","FAIL",'PASS',"FAIL","FAIL","FAIL","PASS","PASS"]
#
# pass_count=0
# fail_count=0
#
# for result in results:
#     if result=="PASS":
#         pass_count+=1
#     elif result=="FAIL":
#         fail_count+=1
#
# print("PASS =",pass_count)
# print("Fail =",fail_count)
# print("************************************")
# print("PASS =",results.count("PASS"))
# print("FAIL =",results.count("FAIL"))


# Program 39:
# WAP to get exactly failed test's


# automation_output={
# "Login" : "Pass",
# "Payment" : "Fail",
# "Logout" : "Pass",
# "Profile" : "Fail"
# }
# for test,status in automation_output.items():
#     if status=="Fail":
#         print(test)


# Program 40:
# Compare API expected Vs Actual Output
# print("*************************************")
# expected ={"name" : "Basavana" , "Status":"Active"}
#
# actual ={"name" : "Basavana" , "Status":"Inactive"}
#
#
# for key in expected:
#     if expected[key]!=actual[key]:
#         print("Mismatch")
#         print(key)
#         print()
#         print("Expected  =", expected[key])
#         print("Actual =", actual[key])
#
#
# if expected["name"]==actual["name"]:
#     if expected["Status"]==actual["Status"]:
#         print("Pass")
#     else:
#         print("Fail")
#
# assert expected["name"]==actual["name"]
# assert expected["Status"]==actual["Status"]


# Program 41:
# Remove Duplicate API Ids
# ids=[101,201,301,401,501,101,101,201,401,301,101]
# unique_ids=[]
#
# for id in ids:
#     if id not in unique_ids:
#         unique_ids.append(id)
# print(unique_ids)
#
# print(list(set(unique_ids)))
#
# print(list(dict.fromkeys(ids)))


# Program 42:
# Find Missing values in API data
# user={"name" : "Jhon", "email" : "", "Phone": None}
#
# print("Missing")
# for key,value in user.items():
#     if value == "" or value is None:
#         print(key)


# Program 43:
"""
**********
**********
**********
**********
**********
**********
**********
**********
**********
**********


n=int(input("Enter a number of rows: "))
for i in range(n):
   print("*"*n)
"""
#program 44 - WAP to count the number of objects created for a class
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








#Program 44:
12345678910
12345678910
12345678910
12345678910
12345678910
12345678910
12345678910
12345678910
12345678910
12345678910
12345678910


n=int(input("Enter a number of rows: "))
for i in range(1,n+1):
   for j in range(1,n+1):
       print(j , end='')
   print()


#Program 45:
11111111111
2222222222
3333333333
44444444444
55555555555
666666666666
777777777777
888888888888
999999999999
101010101010101


n=int(input("Enter a number of rows: "))
for i in range(1,n+1):
   for j in range(1,n+1):
       print(i , end='')
   print()


#Program 46:
AAAAAAAAAAAAAA
BBBBBBBBBBBBB
CCCCCCCCCCCC
DDDDDDDDDDDDDDDD
EEEEEEEEEEEEEEEEEE
FFFFFFFFFFFFFFFF
GGGGGGGGGGGG
HHHHHHHHHHHH
IIIIIIIIIIIII
JJJJJJJJJJJJ


n=int(input("Enter a number of rows: "))
for i in range(1,n+1):
   for j in range(1,n+1):
       print(chr(64+i) , end='')
   print()


#Program 47:
ABCDEFGHIJ
ABCDEFGHIJ
ABCDEFGHIJ
ABCDEFGHIJ
ABCDEFGHIJ
ABCDEFGHIJ
ABCDEFGHIJ
ABCDEFGHIJ
ABCDEFGHIJ
ABCDEFGHIJ


n=int(input("Enter a number of rows: "))
for i in range(1,n+1):
   for j in range(1,n+1):
       print(chr(64+j) , end='')
   print()

#Program 48:
10987654321
10987654321
10987654321
10987654321
10987654321
10987654321
10987654321
10987654321
10987654321
10987654321
10987654321


n=int(input("Enter a number of rows: "))
for i in range(1,n+1):
   for j in range(1,n+1):
       print(n+1-j , end='')
   print()


#Program 49:
101010101010101
999999999999
888888888888
777777777777
666666666666
55555555555
44444444444
3333333333
2222222222
11111111111


n=int(input("Enter a number of rows: "))
for i in range(1,n+1):
   for j in range(1,n+1):
       print(n+1-i , end='')
   print()




#Program 50:
JJJJJJJJJJJJ
IIIIIIIIIIIII
HHHHHHHHHHHH
GGGGGGGGGGGG
FFFFFFFFFFFFFFFF
EEEEEEEEEEEEEEEEEE
DDDDDDDDDDDDDDDD
CCCCCCCCCCCC
BBBBBBBBBBBBB
AAAAAAAAAAAAAA


n=int(input("Enter a number of rows: "))
for i in range(1,n+1):
   for j in range(1,n+1):
       print(chr(65+n-i) , end='')
   print()




#Program 51:
JIHGFEDCBA
JIHGFEDCBA
JIHGFEDCBA
JIHGFEDCBA
JIHGFEDCBA
JIHGFEDCBA
JIHGFEDCBA
JIHGFEDCBA
JIHGFEDCBA
JIHGFEDCBA




n=int(input("Enter a number of rows: "))
for i in range(1,n+1):
   for j in range(1,n+1):
       print(chr(65+n-j) , end='')
   print()
"""

# Program 52: Right Angle Triangle :
# Approach 1
n = int(input("Enter a number of rows: "))
for i in range(1, n + 1):
    print("*" * i)

# Approach 2
n = int(input("Enter a number of rows: "))
for i in range(1, n + 1):
    for j in range(i):
        print("*", end='')
    print()

#fibonacci series
# n=int(input("Enter the number : "))
# a=0
# b=1
# for i in range(n):
#     print(a,end="  ")
#     a,b=b,a+b

#Armstrong number
num=int(input("enter a number : "))
sum=0
temp=num
digits = len(str(num))
while temp>0:
    digit=temp%10
    sum=sum+digit**digits
    temp=temp//10

if num==sum:
    print("Armstrong number")
else:
    print("Not armstrong number")


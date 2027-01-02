"""
#Syntax Error

The Errors which occurs due to invalid syntax are called Syntax errors .

	Eg :

		a. x=BG
		b. Print"Hello"
		c. Def m1()
			Pass()


# Runtime Error

It is Also known as Exceptions .

While executing the program if something goes wrong because of the end user input or programming logic or memory problem etc. then we will get run-time errors .

Eg : print(10/0) --> we will get ZeroDevision error

Exceptions :

An unwanted and unexpected event that disturbs the normal flow of the program is called Exception.


"""
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    result = a / b

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Please enter valid numbers")

else:
    print("Result:", result)

finally:
    print("Program execution completed")

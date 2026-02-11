#if statement
"""
if-statement specifies a block of code to be executed if condition is true
if condition
    block of code to be executed if condition is true
"""
x=21
if x<10:
    print(f"{x} is greater than 10")
"""
if..else
if condition:
   block of code to be executed if condition is true
else:
   block of code to be executed if condition is false    
    """
#a program that checks if a user is eligible to vote
age=12
if age>=18:
    print("you are eligible to vote")
else:
    print("you are not eligible to vote")
#a program that asks user for age and checks if they can drive
user_age=int(input("enter your age"))
if user_age>=18:
    print("you can drive")
else:
    print("you cannot drive")
 #a program that asks user for a number and checks if
 # the number is even or odd .hintevenumber%2==0
num=int(input("enter a number to check if even or odd"))
if num%2==0:
     print(f"{num} is an even number")
else:
     print(f"{num} is an odd number")
 #a program that asks user for two numbers and prints the greater number
if user_age>=21:
    print("you are qualified to get a job")
else:
    print("you cannot get a job")
f=8
if f>15:
    print(f"{f} is less than 15")


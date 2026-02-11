#function with return keyword return a value
#function that add two numbers
from itertools import product

from PIL.ImageChops import multiply


def addtwonumbers(f,n):
    sum=f+n
    return sum
#calling the function and storing returned value in variable
result=addtwonumbers(45,21)
print("the sum is",result)
#way two
print(addtwonumbers(451,244))
#function that multiplies 3 numbers
def multiply(b,n,m):
    return b*n*m
#calling the function
print(multiply(4,2,3))
#function that checks if a number is even or odd
def evenorodd(c):
    if c%2==0:
        print(c,"is an even number")
    else:
        print(c,"is an odd number")
#get user input
num=int(input("enter a number to check if even or odd"))
#calling the function
evenorodd(num)
#function that finds maximum of two numbers
def maximum(x,y):
        return max(x,y)
print(maximum(5,3))
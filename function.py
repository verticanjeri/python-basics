#functions-perform a specific task
"""
def functionname():
    block of code
"""
def demo():
    print("hello goodafternoon")
#calling the function
demo()
demo()
def demo2():
    print("hello goodmorning" )
# another function with parameter
def greetings(name):
    print("hello",name)
#calling the function
greetings("vertica")
greetings("john")
#a function with multiple parameters
def studentInfo(first_name,age):
    print(f"hello {first_name} you are {age}years old")
#calling the function
studentInfo("vertica",19)
studentInfo("njeri",21)
#a function that calculates area of rectangle l*w
def areaofrectangle(width,height):
    area=width*height
    print(f"the area of rectangle with width {width} and height {height} is {area}")
#calling the function
areaofrectangle(50,56)
areaofrectangle(75,44)
#a function that calculates area of a triangle
def areaoftriangle(base,height):
    area=0.5*base*height
    print(f"the area of triangle with base {base} and height {height} is {area}")
#calling the function
areaoftriangle(478,47)
areaoftriangle(455,566)




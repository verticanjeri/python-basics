#inheritance a child class inherites attributes and methods from the parent class
#super/parent class
class animal:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def speak(self):
        return f'hello'
    def supermethod(self):
        return f'hello form a method in a super class'
#child/sub class
class dog(animal):
    def speak(self):
        return f'bark bark'
    def chrome(self):
        return f'hello from a method in dog class'
class cat(animal):
    def speak(self):
        return f'meow meow meow'
    def luna(self):
        return f'hello from a method in cat class'
#create a dog object
#add speak method-meow
#add a class cat that inherits from animal
mydog = dog("poodle",3)
print(mydog.name)
#create a cat object
mycat=cat("whiskers",2)
print(mycat.name)
#call a parent method
print(mydog.supermethod())
print(mycat.supermethod())
#overridding method
print(mydog.speak())
print(mycat.speak())
#calling our own method
print(mydog.chrome())
print(mycat.luna())
#class is a blueprint for creating objects
#object is an instance of a class
#object-attributes and methods
class Employee:
    def __init__(self, first_name, last_name,department,salary):
        self.first_name = first_name
        self.last_name = last_name
        self.department = department
        self.salary = salary
        #return a readable string when you print object
    def __str__(self):
            return f'{self.first_name} {self.last_name} department {self.department} {self.salary}'
    def annual_salary(self):
        return f'{self.salary *12} '
    def fullname(self):
        return f'{self.first_name} {self.last_name}'
#create an object
emp1=Employee("James",'Smith',"Software Engineer",500000)
#another
emp2=Employee("Vertica",'njeri',"IT",100000)
#access the attribute value
print(emp1.first_name)
print(emp1.last_name)
print(emp1.department)
print(emp2.first_name)
print(emp2.last_name)
print(emp2.department)
#printing first object
print(emp1.salary)
#calling the annual_salary()
print(emp1.annual_salary())
print(f'{emp1.first_name} salary is {emp1.annual_salary()}')
#print second object
print(emp2.fullname())
#calling the annual_salary()
print(emp2.annual_salary())
print(f'{emp2.first_name} salary is {emp2.annual_salary()}')
#calling the full name()
print(emp1.fullname())
print(emp2.fullname())
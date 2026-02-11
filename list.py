#list=used to multiple elements in a single variable
#list is ordered, changeable and allows duplicate
students=["Riannah","Vertica","Njeri","Faith"]
mynums=[56,45,24,54]
print(students)
print(mynums)
print(type(students))
print(type(mynums))
#len()-length
print(len(students))
print(len(mynums))
#accesing list item
print(students[0])
print(students[3])
#modifying list item
print(students)
students[1]="Vertica"
print(students)
#list methods,append(),remove(),pop()
#append-adds an item at the end
students.append("Lamech")
print(students)
#remove -removes a specific item
students.remove("Riannah")
print(students)
#insert()-adds an element at specific index
students.insert(1,"Ashford")
print(students)
#looping through a list
for x in students:
    print(x)


#dictionary-stores data in key: value pairs
student={
    "name":"vertica",
    "age":18,
    "course":"MIT"
}
print(student)
print(type(student))
#accessing the values
print(student["name"])
print(student["course"])
#adding a key value
student["city"]="nairobi"
print(student)
#updating a value
student["course"]="cyber security"
print(student)
#accessing all keys.keys
print(student.keys())
#values()
print(student.values())
#items()
print(student.items())
#loop through all the keys
for key in student.items():
    print(key)
#loop through all the values
for value in student.items():
    print(value)
#loop through all items
for x,y in student.items():
    print(x, ":",y)


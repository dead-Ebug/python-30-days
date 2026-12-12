# Day 2 worked examples. Run this file with Python 3.

print("1. Read your first assignment")
name = "John"
print(name)
print("name")

print()

print("2. Recognize text and numbers")
age = 30
print(age + 1)
print(age)

age = age + 1
print(age)

print()

print("3. Read and change a list")
fruits = ["apple", "banana", "cherry"]
print(fruits[0])
print(fruits[1])

fruits[1] = "mango"
print(fruits)

print()

print("4. Read a tuple")
point = (3, 4)
print(point[0])
print(point[1])

point = (7, 4)
print(point[0])

print()

print("5. Read and change a dictionary")
person = {"name": "Alice", "age": 25}
print(person["name"])
print(person["age"])

person["age"] = 26
print(person["age"])

person["city"] = "Chicago"
print(person["city"])

print()

print("6. Check a value's type")
age = 30
print(type(age))

age = "30"
print(type(age))

print()

print("7. See why type matters")
print(30 + 1)
print("30" + "1")

age = "25"
print(age + "1")

print()

print("Put it together")
name = "John"
age = 30
height = 6.1
fruits = ["apple", "banana", "cherry"]
point = (3, 4)
person = {"name": "Alice", "age": 25}

print(name)
print(age + 1)
print(fruits[0])
print(point[1])
print(person["name"])

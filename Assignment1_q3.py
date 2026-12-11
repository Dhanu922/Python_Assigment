#Q3. What does the id() function return? Is the value returned by id() same for two variables holding the same value?
a = 10
b = 10

print(id(a))
print(id(b))


#The id() function returns the unique identity of an object during its lifetime
#If two variables refer to the same object, their id() values will be the same

a = [10]
b = [10]

print(id(a) == id(b))
#two different objects can hold the same value and still have different IDs.
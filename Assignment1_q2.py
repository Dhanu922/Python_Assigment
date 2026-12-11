#Q2. What is the difference between the following? 
# a=10
# b=10
# and
# a=[10]
# b=[10] 
# Explain using id().


a = 10
b = 10

print(id(a))
print(id(b))
#two variables refer to the same object, their id() values will be the same

a=[10]
b=[10] 
print(id(a))
print(id(b))
#Both lists contain the same value, but they are two different list objects with different identities
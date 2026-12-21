#6. Write a program to display data type, memory address and size in bytes.



import sys

x = input("Enter a value: ")

print("Data type:", type(x))
print("Memory address:", id(x))
print("Size in bytes:", sys.getsizeof(x))
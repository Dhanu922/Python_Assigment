#Q4. What is the purpose of getsizeof()? Why is memory size different for different data types?
import sys


a = 10
b = 10.5
c = "Python"

print(sys.getsizeof(a))
print(sys.getsizeof(b))
print(sys.getsizeof(c))

#The getsizeof() function is used to find the memory size occupied by an object in bytes.
#Different data types use different amounts of memory.
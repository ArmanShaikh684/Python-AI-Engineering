"""
Identity Operators are used to compare the objects if both objects are actually of same data type and share same memory location.

is -  checks if two variables point to the same object (same memory location)

is not - checks if two variables point to different objects.
"""

n1 = 5
n2 = 5

a = [1,2,3]
b = [1,2,3]
c = a

s1 = "hello"
s2 = "hello"

print(n1 is n2)
print(n1 is not n2)

print( a is b)
print ( a is not b)
print( a is c)
print (c is a)

print(s1 is s2)
print(s1 is not s2)

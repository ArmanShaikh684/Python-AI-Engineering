"""
Membership operators - used to test whether a value exists within a sequence  such as strings, lists or tuples.

in - 
not in - 
"""

list = [1,2,3,4]
fruits = ['apple' , 'grapes' , 'pineapple']
s = "hello"
num = 12344556
d = {1:'arman' , 2:'shaikh' , 3:'engineer'}

print(2 in list)
print(34 not in list)

print('e' in s)
print('E' in s)
print('w' not in s)

print('Fruits:' , 'apple' in fruits)

#print(1 in num) - it is not possible in integer type

print(1 in d)
print(5 not in d)
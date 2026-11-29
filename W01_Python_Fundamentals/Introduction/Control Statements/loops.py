
i=1
while ( i <=5) : 
    print(i)
    i+=1

# for loop is used mainly when data type are list , set , tuple , dictionary , string

list = [1,2,3,4,5]
print(list)
for i in list : 
    print(i+1)

string = "arman"
for s in string:
    print(s,end="")  

print()

#range()
for i in range(1 , 11):
    print(i , end=",")  

#Nested Loops
for i in range(1 , 3):
    for j in range(3 , 7) :
        print(i , j)

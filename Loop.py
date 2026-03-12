#Loop increment
"""for i in range(1,11,1):
    print(i)"""

#Loop decrement
"""for i in range(10,0,-1):
    print(i)"""

#Loop using string
"""a = "BESTON"
for i in a:
    print(i)"""

#Addition using loop
"""sum = 0
for i in range(1,6):
    sum+=i
print(sum)"""

#Multiplication using loop
"""sum = 1
for i in range(1,6):
    sum*=i
print(sum)"""

#Factorial using loop
"""fact = 1
for i in range(1,6):
    fact = fact * i
print(fact)"""

#Factorial using run time input
"""a = int(input("Enter a number:"))
fact = 1
for i in range (1,a+1):
    fact*=i
print(fact)"""

#Divisible values
"""a = int(input("Enter the number:"))
for i in range(1,a+1):
    if a%i==0:
        print(i)"""

#Sum of the divisor
""""a = int(input("Enter the number:"))
sum=0
for i in range(1,a+1):
    if a%i==0:
        sum+=i
print(sum)"""

#Prime number or not
"""a = int(input("Enter the number:"))
count = 0
for i in range(1,a+1):
    if a%i==0:
        count+=1
print(count)
if count == 2:
    print(a,"is a prime number")
else:
    print(a,"is not a prime number")"""

#Star pattern
"""for i in range(1,5):
    for j in range(i):  
        print("*",end =" ")
    print()"""

#Number pattern
"""for i in range(1,10):
    for j in range(i):
        print(i,end =" ")
    print()"""

"""for i in range(9,0,-1):
    for j in range(i):
        print(i,end =" ")
    print()"""

#printing Alphabet
"""a=65
for i in range(1,8):
    for j in range(i):
        print(chr(a),end=" ")
        a+=1
        if a>90:
            a=65
    print()"""

#Printing number in reverse order
"""a=10
for i in range(1,7):
    for j in range(i):
        print(a,end=" ")
        a-=1
        if a<0:
            a=11
    print()"""

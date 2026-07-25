#loops in lists
#while loop and for loop
#Print numbers from 1 to 10.
i=0
while i<=10 :
    print(i)
    i+=1

#Print numbers from 10 to 1.
i=10
while i>=0:
    print(i)
    i-=1

#Print even numbers from 1 to 100.
i=0
while i<=100 :
    print(i)
    i+=2

#Print odd numbers from 1 to 100.
i=1
while i<=100 :
    print(i)
    i+=2

#Find the sum of numbers from 1 to N.
n=int(input("enter ur num : "))
i=1
total=0
while i<=n:
    i+=1
    total=total+i
    print(total)

#Find the squares of a number.
i=0
while i<=10 :
    print(i*i)
    i+=1

#Find the Factorial of a number.
n=int(input("enter your factorial number : "))
i=1
fact=1
while i<=n :
    fact=fact*i
    i+=1
print(fact)

#Check if a number is a palindrome.
original_word = "ENGINEER"
reversed_word=""
for character in original_word :
    reversed_word=character+ reversed_word
    
print("reversed :" ,reversed_word)

if original_word == reversed_word :
    print("polindrome")
else:
    print("not a polindrome")
    
#reverse a num
num = input("enter your number : ")

reversed_number = ""
for i in num :
    reversed_number = i + reversed_number

print(reversed_number)
             
#Find the sum of the digits of a number
num = int(input("enter your number : "))
sum = 0
i=1

while i<=num :
    sum = sum+i
    i+=1
print(sum)

#Find the Largest Digit (Using for Loop)
number = input("enter a radom num : ")
largest = 0

for i in number :
    i = int(i)

    if i > largest :
        largest = i
print("largest number in the digit: ", largest )

#Count the frequency of each character in a string.
word = "banana"
b = word.count("b") 
a = word.count("a")
n = word.count("n")

#find a non repeating character in a word
word = "aaccgddejnn"
for i in word:
    if word.count(i)==1:

     print(i)

#create patterns using loops
for i in range (1,9):
    for j in range(i+1):
        print(j,end="")
    print()

for i in range(5,0,-1):
    for j in range(i+1):
        print(i,end="")
    print()

rows=5
cols=5
for i in range(rows):
    for j in range(cols):
        print("*",end="")
    print()

for i in range(0,10):
    for j in range(i+1):
        print("*", end="")
    print()
#same oop but reverse
m=1
n=20
for i in range(m, n):
    for j in range(n-i-1):
        print("", end="")
    for k in range(i):
        print("*", end="")
    print()
#for leftangle
for i in range(0,10):
    for j in range(10-i-1):
        print(" ", end=" ")
    for j in range(i):
        print("*",end=" ")
    print()

#for loops
for i in range(1,11):
    print(i)
for i in range(1,11):
    print(i *(i*i))
for ch in "python":
    print(ch)
sum=0
for sum in range(1, 101):
    total=+1
    print(sum)
n = 5
fact = 1
for i in range(1, n + 1):
    fact *= i
print(fact)
for i in range(1000):
    x='its me '
    print(f"{i}. {x}",end="")
num=[1,2,3,4,5]
for i in reversed(num):
    print(i,end="")
#boolas
print(5>2)
#lists
#reverse a list
a=[1,2,3,4,5,6,7,8,9,0]
a.sort(reverse=True)
print(a)
print(len(a))
b=[11,12,13,14,15,16,17,18,19,20]
a.extend(b)
print(a)
a=[1,2,3,4,5]
A=[6,7,8,9,0]
a.extend(A)
print(a)
#using list create even odd num in diff lists
even=[]
odd=[]
for i in range(1,101):
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)
print(even)
print(odd)
m=A.copy()
print(m)
#pattrerns
for i in range(9,0,-1):
    for j in range( i+1):
        print("*",end="")
    print()

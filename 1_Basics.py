#basics of Python
print("hello")
print("manvith")
print("reddy")

#variables in python
"""variables are used to store and assign values"""
#examples of variables(it stores all data types)
a = "manvith"
b = 5
c = True

#comments in python
#this is a comment("#" is used for single line comments)
#for double or multi-line comment use (""" , """)
"""this is the
multi-line comment
in python"""

#statements in python
#using print statement wee print so many statements or lines
print("this is apple")
print("this is banana")
print("this is carrot")
print("this is dog")

#another method to print statements
print("hello");print("nice to meet you");print("heve a nice day")

#text in python must be in either single quotes or double quotes
#numerical  data type and must be without any quotes 
x="aaaa"
y=12

#Print Without a New Line
#user end =" "parameter 
print("Hello Manvith Reddy",end= " ")
print("Nice to meet you")


#to print numbers
print(1)
print(12)
print(123)
print(1234)

#we perform mathematical operations inside a print statement
print(1*2)
print(2+3)
print(3-2)
print(4/2)
print(5//2)
print(10%5)

#Mix Text and Numbers
#we write text and number in a single print statement with seperated by a comma
print("I am",20,"years old")

#data types in python
x = "Hello World" #	str	
x = 20	#int	
x = 20.5 #float	
x = 1j	#complex	
x = ["apple", "banana", "cherry"]	#list	
x = ("apple", "banana", "cherry")	#tuple	
x = range(6)	#range	
x = {"name" : "John", "age" : 36}	#dict	
x = {"apple", "banana", "cherry"}	#set	
x = True       #boolean

#to print type of the data type
print(type(8))

#casting in python
#it means change one data type to another
x="3"
y=int(x)
z=float(x)
a=str(x)

#slicing in python 
#In a string
x = "manvithreddy"
#index starts from 0
print(x[1:])#print from index 1 to last index of a string
print(x[:5])#print from index 0 to 4 index of a string(except last index value).
print(x[:])#empty values means print all index from 0 to last insex of a string.

#there is a one index point call step(start:stop:step)
#step means how many index value it skips
print(x[3:9:2])


#booleans in python
#it return eithr "True" or "False" for a state-ment
print(2>7)
print(5==5)
print(5<10)
#it returns true if we assign any value for a variable like num , str , list ,tuple............
print(bool("a"))
print(bool(5))
print(bool(("a","b","c")))
print(bool(["a","b","c"]))

#some values are False like empty list, empty set, empty tuple, None, 0, "", Fales
print(bool(0))
print(bool({}))
print(bool([]))
print(bool(False))
print(bool(""))

#Check if an object is an integer or not:
x = 200
print(isinstance(x, int))


#python match
#ATM menu
unit = 2
match unit :
    case 1 :
        print("Check Balance")
    case 2 :
        print("Deposit")
    case 3 :
        print("Withdraw")
    case 4 :
        print("Exit")


#create a menu for a restaurant
item = 2
match item : 
    case 1 :
      print("pizza")
    case 2 :
      print("Burger")
    case 3 :
      print("Biryani")
    case 4:
      print("dosa")
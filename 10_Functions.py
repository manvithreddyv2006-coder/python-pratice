#to create a function 
def greet():
    print("hello i'm function")
#funtion has a block of code which runs whem you called.
#call a function
greet()

#you write code in function for one time but calls when ever yoyu want tbhers's no matter how many times.
greet()
greet()
greet()

#we use "pass" statement to skip the function.
def manvith():
    print("hello baby")
    pass

#we use one argument
def function(name):
    return("hello "+name)
print(function("anuradha"))

#we also use arguments like-------
def add(a,b):
    return(a+b)
print(add(9,4))

#default arguments
def function1(name="krishna reddy"):
    print("hi ",name)

function1()
function1("anuradha")
function1("manureddy")
function1("manvithreddy")

#key word-arguments
def details(name,marks,classes):
    print(f"my name is {name} and my marks is {marks} and {classes}")
#positional arguments
details(name="manvith", marks=99 ,classes=2)
#positional and missing aguments
details("manvith" ,90,5)
details(name="manvith",marks=86,classes=8)
details("manvith",classes=8,marks=86)


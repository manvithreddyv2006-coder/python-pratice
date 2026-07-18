x="veeradimmu"
y="manvithreddy"
z= 19
print("first name : " + x)
print("name : " + y)
print("age :" , z)
x=[1,2,3,4,5,6,7,8,9]
print(x[1])
#this is us-using opps concept
class manvith:
    def __init__(self, name, age, marks):
        self.name=name
        self.age=age
        self.marks=marks
m1=manvith("anu",19,12)
print(m1.name)
print(m1.age)
print(m1.marks)
#problems
class student:
    def __init__(self, name, grade="A"):
        self.name=name
        self.grade=grade

s1=student("Anna","A")
print(s1.grade)
s1.grade="b"
print(s1.grade)      
#problems
class student:
    def __init__(self, name, age):
        self.name=name
        self.age=age
p1=student("manogna", 22)
print(p1.name)
#calculator
class calculater:
    def add(self,a,b):
        return a+b
    def mul(self,a,b):
        return a*b
Cal=calculater()
print(Cal.add(5,3))
print(Cal.mul(5,10))
#2method
class calculater:
    def add(self,a,b):
        return (a+b)
    def mul(self,a,b):
        return a*b
Cal=calculater()
print(Cal.add(5,3))
print(Cal.mul(5,5))
#using range keyworld
class Rectangle:
  def __init__(self, width, height):
     self.width=width
     self.height=height
  def area(self):
    return self.width*self.height
  def __str__(self):
      return f" the area is {self.width*self.height}"
r1=Rectangle(5,3)
print(r1)
#inheritance concept
class animal:
    def __init__(self, name):
        self.name=name
    def speak(self):
        print(self.name)
class dog(animal):
    def __init__(self , name):
        animal.__init__(self, name)
d1=dog("rex")
d1.speak()
#pratice inheritence problems more
class person:
    def __init__(self,name, age):
        self.name=name
        self.age=age
    def display(self):
        print(f" I am {self.name} and I am {self.age} old.")
class student(person):
    def __init__ (self, name, age, marks):
        super().__init__( name, age)
        self.marks=marks
    def display(self):
        print(f"my marks are{self.marks}")
x=student("manvith", 19, 80)
x.display()
#polymorphism concept
class cat:

    def sound(self):
        print("meow")
class fox:
    
    def sound(self):
        print("oooooooooooowwwwwwww")
class dog:
    
    def sound(self):
        print("bowwwwwwwwww")        
animals=[cat(),fox(),dog()]
for a in animals:
    a.sound()
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello World")
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello user")
#for upper case
name="manvith"
print(name.upper())
x=name.upper()
print(x)
y=name.lower()
print(y)
x='hello world'
print(x.split())
#freecodecamp employee card work shop
first_name = 'John'
last_name = 'Doe'
full_name = first_name + ' ' + last_name
address = '123 Main Street'
address += ', Apartment 4B'
employee_age = 28
employee_info = full_name + ' is ' + str(employee_age) + ' years old'
print(employee_info)
experience_years = 5
experience_info = 'Experience: ' + str(experience_years) + ' years'
print(experience_info)
position = 'Data Analyst'
salary = 75000
employee_card = f'Employee: {full_name} | Age: {employee_age} | Position: {position} | Salary: ${salary}'
print(employee_card)
employee_code = 'DEV-2026-JD-001'
department = employee_code[0:3]
print(department)
year_code = employee_code[4:8]
print(year_code)
initials = employee_code[9:11]
print(initials)
last_three=employee_code[-3:]
print(last_three)
#build a apply discount function
def apply_discount(price , discount):
    # Check price type FIRST
    if not isinstance(price, (int, float)):
        return "The price should be a number"
    
    # Check discount type
    if not isinstance(discount, (int,float)):
        return "The discount should be a number"
    
    if price <= 0:
        return "The price should be greater than 0"
    
    if discount < 0 or discount > 100:
        return "The discount should be between 0 and 100"
    
    return price - (price * discount / 100)
    print(apply_discount(74.5, 20.0))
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
#oops
x="veeradimmu"
y="manvithreddy"
z= 19
print("first name : " + x)
print("name : " + y)
print("age :" , z)
x=[1,2,3,4,5,6,7,8,9]
print(x[1])
#this is us-using opps concept
class manvith:
    def __init__(self, name, age, marks):
        self.name=name
        self.age=age
        self.marks=marks
m1=manvith("anu",19,12)
print(m1.name)
print(m1.age)
print(m1.marks)
#problems
class student:
    def __init__(self, name, grade="A"):
        self.name=name
        self.grade=grade
s1=student("Anna","A")
print(s1.grade)
s1.grade="b"
print(s1.grade)      

a=int(input())
b=int(input())
print(a+b)

#clculator
# Calculator Project

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error! Division by zero is not allowed."
    return a / b


while True:
    print("\n===== CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "5":
        print("Thank you for using the calculator!")
        break

    if choice in ["1", "2", "3", "4"]:
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == "1":
                print("Result =", add(num1, num2))

            elif choice == "2":
                print("Result =", subtract(num1, num2))

            elif choice == "3":
                print("Result =", multiply(num1, num2))

            elif choice == "4":
                print("Result =", divide(num1, num2))

        except ValueError:
            print("Please enter valid numbers!")

    else:
        print("Invalid choice! Please select from 1 to 5.")
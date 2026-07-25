#Arithmetic Operators...............................................
#it perform mathematical operations
a = int(input("enter first number : "))
b = int(input("enter second number : "))
print("Additon: ",a+b)
print("Subctration: ",a-b)
print("Multiplication: ",a*b)
print("Division: ",a/b)
print("floor division: ",a//b)
print("remainder: ",a%b)
print("Exponent value: ",a**b)

#Calculate Simple Interest
principal_amount=int(input("enter principal amount: "))
rate_of_intrest=int(input("enter rate of intrest: "))
time_period= float(input("enter time period: "))

unit=input("enter units(days/month/year): ")
if unit == "days":
  days_intrest = (principal_amount*rate_of_intrest*time_period)/(100*360)
  print("total money: ",principal_amount+ days_intrest)
elif unit == "months" :
  time_period =time_period
  month_intrest = (principal_amount*rate_of_intrest*time_period)/100
  print("total money: ",principal_amount+month_intrest)
elif unit == "years" :
  years_intrest =(principal_amount*rate_of_intrest*(time_period*12))/100
  print("total money: ",principal_amount+years_intrest)
else:
  print("invalid")
  exit()





#Assignment operator...............................................................................................................................
# A bank account has ₹10,000. Deposit ₹2,500 and withdraw and deposit using assignment operators.
balance = 10000
unit = input("enter your option(withdrawwl/diposit/check balance): ")

if unit == "withdrawal" :
  withdrawal_amount = int(input("enter your withdrawal amount: "))
  balance -= withdrawal_amount
  print("withdrawal successful")
elif unit == "deposit" :
  deposit_amount = int(input("enter your deposit amount: "))
  balance += deposit_amount
  print("deposit successful")
elif unit =="check balance" :
  balance == balance
  print(balance)
else:
  print("Invalid ")
  exit()


#Comparison Operators
#Check whether a student has passed (marks >= 35).

marks = int(input("Enter your marks: "))

if marks<=35 :
  print("student fail")
elif marks==35:
  print("pass")
elif marks>=90 :
  print("excellent performance")
elif marks>=35 :
  print("student passed")


#Logical Operators
#Check whether a user is eligible to vote.
#Conditions:
#Age >= 18
#Citizen = True
age = int(input("enter you age : "))
citizen  =bool("Your are a citizen(True/False) : ")
if age>=18 and citizen == True:
  print("Eligible to vote")
else:
  print("Not eligible to vote")

#Identity Operators
#Create two lists.
#Check whether they refer to the same object using "is".

list = ["a","b","c","d"]
list = [1,2,3,4]

print(list is list)
print(list is not list)


#Membership Operators
#Check whether a username exists in a list of registered users.
registered_users = ["manvith", "rahul", "priya", "sai"]

username = input("Enter username: ")

if username in registered_users:
    print("Username exists.")
else:
    print("Username does not exist.")

list=["apple","banana","carrot","mango","graphs"]
if "dog" not in list :
  print("yes")
else:
  print("not")
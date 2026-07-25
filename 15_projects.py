# Exercise 1.2: Age Calculator
# Calculate current age based on birth year

import datetime

# 1. Ask for Birth Year
birthyear = int(input("Birth year: "))

# 2. Get Current Year
Currentyear = datetime.date.today().year

# 3. Calculate Age
Age = Currentyear - birthyear

# 4. Print the result
print(f"You are approximately {Age} years old.")


#check if a numbef even or odd
num = int(input("enter a number: "))
while True: 
   
   if num%2==0:
    print("its an even number")
   else:
    print("its an odd number")


   choice = input("do u want continue?").lower()
   if choice == "no":
    print("program end")
    break

# Write a program to calculate tax and total cost
# 1. Ask for inputs
Item_name = input("Enter item name: ")
Price = float(input("Enter price: "))
Quantity = int(input("Enter quantity: "))

# 2. Calculate Subtotal
subtotal = Price * Quantity

# 3. Calculate Tax (5%) and Total
Tax = subtotal * 0.05
Total_Cost = subtotal + Tax

# 4. Print the Receipt
print("\n----- RECEIPT -----")
print("Item Name :", Item_name)
print("Price     :", Price)
print("Quantity  :", Quantity)
print("Subtotal  :", subtotal)
print("Tax (5%)  :", Tax)
print("Total Cost:", Total_Cost)




#python age calculator
Birth_year = int(input("Enter your birth year : "))
while True :
   Current_year = 2026
   age=Current_year - Birth_year
   print("Age: ",age)
   if Birth_year>=2026:
       break




# Number geussing game
Current_year = 2026

while True:
    birth = input("Enter your birth year (or type 'exit'): ")

    if birth.lower() == "exit":
        print("Goodbye!")
        break

    Birth_year = int(birth)
    age = Current_year - Birth_year
    print("Your Age:", age)


# Exercise 1.2: Age Calculator
# Calculate current age based on birth year

import datetime

# 1. Ask for Birth Year
birthyear = int(input("Birth year: "))

# 2. Get Current Year
Currentyear = datetime.date.today().year

# 3. Calculate Age
Age = Currentyear - birthyear

# 4. Print the result
print(f"You are approximately {Age} years old.")

"""Write a program that:
Takes the account balance and withdrawal amount.
Checks if the withdrawal is possible.
If yes, subtract the amount from the balance.
Otherwise, print Insufficient Balance"""

balance=10000
pin=2005

withdrawal_amount=int(input("Enter your withdrawal amount: "))
password = int(input("Enter pin: "))

if pin == password:
    print("processing transaction............")

    if withdrawal_amount <= balance :
        print("Remaining balance :",balance-withdrawal_amount)
        print("Transaction Successful...")
    else:
        print("Insufficient balance")
    
else:
    print("password is incorrect")

    print()

#Online Shopping

"""Write a program that:

Takes the product price.
Takes the user's wallet balance.
If the wallet balance is enough:
Deduct the product price.
Print "Order Placed Successfully".
Otherwise, print "Not Enough Money" """

#program2
product_price=int(input("enter product price: " ))
wallet_money=5000

if product_price <= wallet_money :
    print("money pay by wallet")
    print("remaining cash in wallet :",wallet_money-product_price)
    print("Order placed successfully")
else:
    print("Not enough cash")

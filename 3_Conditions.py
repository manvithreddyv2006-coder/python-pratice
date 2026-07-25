#Calculate Simple Interest
principal_amount=int(input("enter principal amount: "))
rate_of_intrest=int(input("enter rate of intrest: "))
time_period= float(input("enter time period: "))
unit=input("enter units(days/month/year): ")

if unit == "days":
  days_intrest = (principal_amount*rate_of_intrest*time_period)/(100*360)
  print("total money: ",principal_amount+ days_intrest)
elif unit == "months" :
  month_intrest = (principal_amount*rate_of_intrest*time_period)/100
  print("total money: ",principal_amount+month_intrest)
elif unit == "years" :
  years_intrest =(principal_amount*rate_of_intrest*(time_period*12))/100
  print("total money: ",principal_amount+years_intrest)
else:
  print("invalid")
  exit()



# Program: Check Student Pass or Fail using if Condition

student_name = input("Enter student name: ")
roll_number = int(input("Enter roll number: "))
marks = float(input("Enter marks: "))

print("\n------ Student Details ------")
print("Student Name :", student_name)
print("Roll Number  :", roll_number)
print("Marks        :", marks)

# Pass condition
if marks >= 35:
    print("\nResult : PASS")
    print("Congratulations,", student_name + "!")
    print("You have successfully passed the examination.")
    print("You are eligible for the next semester.")
    print("Keep working hard and maintain your performance.")

print("\nThank you for using the Student Result System.")



# Create a tuple of 5 fruits and print it.
tuple1 = ("apple", "banana", "mango", "pineapple", "strawberry")
print(tuple1)

# Print the first and last element.
print(tuple1[0])
print(tuple1[-1])

# Print the third element.
print(tuple1[2])

# Print a slice from index 1 to 3.
print(tuple1[1:4])

# Check whether "banana" exists in the tuple.
if "banana" in tuple1:
    print("Banana exists.")
else:
    print("Banana does not exist.")

# Check whether "python" exists in the tuple.
if "python" in tuple1:
    print("Python exists.")
else:
    print("Python does not exist.")

# Print the length of the tuple.
print(len(tuple1))

# Count how many times "apple" appears.
print(tuple1.count("apple"))

# Find the index of "mango".
print(tuple1.index("mango"))


tuple2 = (10, 20, 30)
tuple3 = (40, 50, 60)

# Join two tuples.
tuple4 = tuple2 + tuple3
print(tuple4)

# Repeat a tuple three times.
print(tuple2 * 3)

# Find the maximum value.
print(max(tuple4))

# Find the minimum value.
print(min(tuple4))

# Find the sum.
print(sum(tuple4))

# Find the length.
print(len(tuple4))

# Check whether 50 exists.
if 50 in tuple4:
    print("50 Found")
else:
    print("50 Not Found")



tuple5 = ("apple", "banana", "mango")

# Convert tuple to list.
list1 = list(tuple5)
print(list1)

# Add a new element.
list1.append("grapes")
print(list1)

# Remove an element.
list1.remove("banana")
print(list1)

# Convert back to tuple.
tuple5 = tuple(list1)
print(tuple5)

student = ("Manvith", 20, "AI")

name, age, branch = student

print(name)
print(age)
print(branch)


colors = ("red", "green", "blue", "yellow")

# Using for loop.
for color in colors:
    print(color)

# Using index.
for i in range(len(colors)):
    print(colors[i])


students = (
    ("Manvith", 90),
    ("Rahul", 80),
    ("Sai", 95)
)

print(students)

# Print first student's name.
print(students[0][0])

# Print second student's marks.
print(students[1][1])


numbers = (10, 5, 20, 15, 25)

print(max(numbers))
print(min(numbers))
print(sum(numbers))
print(sorted(numbers))
print(tuple(reversed(numbers)))



# Count occurrences.
data = (1, 2, 2, 3, 4, 2)
print(data.count(2))

# Join tuples.
a = (1, 2, 3)
b = (4, 5, 6)
c = a + b
print(c)

# Repeat tuple.
print(a * 2)

# Membership.
if 3 in a:
    print("Exists")

# Find index.
print(c.index(5))
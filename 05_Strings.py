# ==============================
# Level 1 – String Basics
# ==============================

# Create a string.
str1 = "Hello Python"
print(str1)

# Print first and last character.
print(str1[0])
print(str1[-1])

# Print third character.
print(str1[2])

# String slicing.
print(str1[0:5])

# Reverse a string.
print(str1[::-1])

# Check whether "Python" exists.
if "Python" in str1:
    print("Python Found")
else:
    print("Python Not Found")

# Check whether "Java" exists.
if "Java" not in str1:
    print("Java Not Found")
else:
    print("Java Found")

# Print length.
print(len(str1))

# Level 2 – String Methods

text = "hello python"

print(text.upper())
print(text.lower())
print(text.title())
print(text.capitalize())
print(text.swapcase())

# Level 3 – Searching Methods

sentence = "Python is easy to learn"

print(sentence.find("easy"))
print(sentence.index("Python"))
print(sentence.count("o"))

# Level 4 – Replace & Split


message = "I like Java"

print(message.replace("Java", "Python"))

words = "Apple Banana Mango"

print(words.split())

joined = "-".join(["Python", "AI", "ML"])
print(joined)


# Level 5 – Remove Spaces

text = "   Hello Python   "

print(text.strip())
print(text.lstrip())
print(text.rstrip())

# ==============================
# Level 6 – Checking Methods
# ==============================

print("python".isalpha())
print("12345".isdigit())
print("Python123".isalnum())
print("HELLO".isupper())
print("hello".islower())
print("Hello".istitle())
print(" ".isspace())

# ==============================
# Level 7 – String Formatting
# ==============================

name = "Manvith"
age = 20

print("Name:", name, "Age:", age)

print(f"Name: {name}, Age: {age}")

print("Name: {}, Age: {}".format(name, age))

# ==============================
# Level 8 – Looping
# ==============================

word = "Python"

for i in word:
    print(i)

for i in range(len(word)):
    print(word[i])

# ==============================
# Level 9 – Comparison
# ==============================

a = "apple"
b = "banana"

print(a == b)
print(a != b)
print(a < b)
print(a > b)

# ==============================
# Level 10 – Concatenation
# ==============================

first = "Hello"
second = "World"

print(first + " " + second)

print(first * 3)

# ==============================
# Level 11 – Encoding
# ==============================

text = "Python"

encoded = text.encode()

print(encoded)

print(encoded.decode())

# ==============================
# Level 12 – Practice Examples
# ==============================

name = "programming"

print(name.count("m"))

print(name.find("g"))

print(name.replace("programming", "Python"))

print(name.startswith("pro"))

print(name.endswith("ing"))

print(name.center(20))

print(name.zfill(20))

print(name.partition("gram"))

print(name.rfind("m"))

print(name.rindex("m"))
dictionary = {
    "Name" : "Manvith Reddy",
    "Graduation year" : 2028,
    "Course" : "B.Tech",
    "Goal" : "AI-Engineer-Remote"
}
print(dictionary)

#ordered,changable,not allow duplication
#ordered(referred using key value)
print(dictionary["Graduation year"])
print(dictionary["Goal"])

#changable means we camn add , remove items after the dictionary creation

#for length of the dictionary
print(len(dictionary))

#for type
print(type(dictionary))

#using dict constructor use build dictionary
dictionary2 = dict(name="priya", age=12, country="Indian")
print(dictionary2)
dictionary2.clear()
new_dictionary=dictionary2.copy()

#using formkeys
keys = ("name", "age", "city")
d = dict.fromkeys(keys, "Not Given")
print(d)

#using get()
student = {"name": "John", "age": 21}

print(student.get("name"))
print(student.get("city"))
print(student.get("city", "Not Found"))

#for keys
student = {"name": "John", "age": 21}

print(student.keys())

#to print values
student = {"name": "John", "age": 21}

print(student.values())

#to delete a key-value
student = {"name": "John", "age": 21}

student.pop("age")

print(student)

#to add more key-values
student = {"name": "John"}

student.setdefault("city", "Hyderabad")

print(student)


#to update dictionary
student = {"name": "John", "age": 21}

student.update({"age": 22, "city": "Delhi"})

print(student)
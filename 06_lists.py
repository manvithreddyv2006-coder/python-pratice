#Level 1 – Basics
#Create a list of 5 fruits and print it.
list0=["apple","banana","mango","pineapple","straberry"]
print(list0)

#Print the first and last element of a list.
print(list0[0])
print(list0[4])

#Replace the third element with another value.#Add a new element to the end of a list.
list0.pop(2)
list0.append("lychee")

#Insert an element at index 2.
list0[2]="Graphs"

#Remove an element using its value.
list0.remove("apple")

#Remove an element using its index.
list0.pop(0)

#Print the length of a list.
print(len(list0))

#Check whether "Python" exists in a list.
if "python" in list0:
    print("Yes,list have python")
else:
    print("No")

#Reverse a list.
list0.reverse()

print( list0)



#Level 2 – List Methods
#sort a list in ascending order.
list1=[5,9,1,6,3,8,9]
list1.sort()
print(list1)

#Sort it in descending order.
list1.sort(reverse = True)
print(list1)

#Copy one list into another.
list2=list1.copy()
print(list2)

#Join two lists.
list3=["carrot","tomato","ladyfinger","apple","banana"]
list4=list1+list3
print(list4)

#clear all elements from a list.
list2.clear()
print(list2)

#Find the index of a given element.
given_element = "tomato"
print(list3.index("tomato"))

#Count how many times "apple" appears.
apples=list3.count("apple")
print(apples)

#Extend one list with another.
list4=[10,20,30]
list5=[40,50,30,60]
list4.extend(list5)
print(list4)

#remove duplicate elements.
unique=[]
for i in list4 :
    if i not in unique :
        unique.append(i)
        print(unique)

#2nd method
num = [1,2,3,1,3,4,6,4,3,9]
num = list(set(num))
print(num)

#Find the second largest number.
numbers = [10, 40, 20, 80, 60]

largest = max(numbers)

numbers.remove(largest)

print(max(numbers))

#lists
data = [1, 2, 2, 3, 4, 2]
d=data.count(2)
print(d)
a = [1, 2, 3]
b = [4, 5, 6]
c=a+ b
print(c)
items = [1, 2, 2, 3, 4, 4, 5]
items.reverse()
i=list(set(items))
print(i)
print(items)
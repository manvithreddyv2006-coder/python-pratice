#sets
#unorder,unchangable,noduplicate
set1 = {"manvith","manogna","anuradha","krishna reddy"}
print(set1)

#duplicates
#it ignores duplicate values
set2 = {"apple","banana","carrot","dragonfruit","graphs","apple"}
print(set2)

#length of the set2
print(len(set2))

#set can store different datatypes
set_1 = {"a","b","c","d","e"}
set_2 = {1,2,3,4,5,6,7}
set_3 = {True,False,1,0}

set_all ={"a",1,True}

print(set_1);print(set_2);print(set_3);print(set_all)
#True and 1 takes as one value
#False and 0 take as one value

#to find datatype

print(type(set_all))

#access methods in set
for item in set1 :
    print(item)

#using range function
for item in range(len(set1)):
    print((item))

#to check item in list (or) not:
if "anuradha" in set1 :
    print("yes")
else:
    print("no")

#to create a set use set()
#firstly set change to list
thisset1=set((1,2,3,4,5,6,7,8,9))
print(thisset1)

#Access set after convertion to list methods
#its access direct value through index
thislist={1,2,3,4,5,6,7,8,9}
print(thislist[8])

#it prints from 0 index to5
print(thislist[:5])

#it prints from index(5) to last item of a list
print(thislist[5:])

#it print from one index value to one index value
print(thislist[3:7])

#its start,stop and step value 
#steps means its skips how many values..........
print(thislist[2:8:2])

#it prints starting to ending of the list values
print(thislist[::])

#it prints stating to ending of the list in reverse format  
print(thislist[::-1])

# to create an array
import numpy as np
arr1=np.array([1,2,3,4,5,6,7,8,9])#1-d array(with single array)
arr2=np.array([
    [1,2,3,4],
    [5,6,7,8]
              ])#2-d array(contains rows and coloumns[1 d arrays])
arr3=np.array([
    [
        [1,2,3],
        [4,5,6]
    ],
    [
        [1,2,3],
        [4,5,6]
    ]
])#3-d arayy (contains 2 d arrays)

print(arr1)
print(arr2)
print(arr3)


#Array indexing(1-d array)
array=np.array([1,2,3,4,5,6,7,8,9])
print(array[0])
print(array[1])
print(array[2])
print(array[3])
#2-d array
arr2=np.array([
    [1,2,3,4],
    [5,6,7,8]
              ])
print(arr2[0,1])
#3-d array
arr3=np.array([
    [
        [1,2,3],
        [4,5,6]
    ],
    [
        [1,2,3],
        [4,5,6]
    ]
])
print(arr3[0,1,2])
#negetive indexing
print(arr3[1,1,-3])

# Slicing(starting value not included ending not included)
#ther are two types slicing and negetive slicing
manvith= np.array([10,20,30,40,50,60,70,80,90])
print(manvith[1:8])
print(manvith[1:3])#starting value not included
#negitive indexing
print(manvith[-1:-3])
print(manvith[1:])
print(manvith[:-1])

#data types
#strings-s
#int-i
#complex-c
#boolean-b
#float-f
# copy and view
data= np.array([1,2,3,4,5,6,7,8,9])
copy_data=data.copy()
view_data=data.view()
data[0]=10  
print(view_data)
print(copy_data)
#shape of array
shapes=np.array([1,2,3,4,5,6,7,8,9,11,12,13], ndmin=5)
print("shape of the array:", shapes.ndim)
print(shapes.shape)
newshape1=shapes.reshape(12)
print(newshape1)
#(elemements)(4)1-d
#(rows ans coloums)(3,4)2-d
newshape2=shapes.reshape(3,4)
newshape3=shapes.reshape(2,2,3)
print(newshape2)
print(newshape3)
#(blocks rows and coloms)(2,3,4)3-d
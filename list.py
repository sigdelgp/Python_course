products=["samsung","apple","xiaomi",'redmi'
          ]
#check product type
print (type(products))
print (products)

#access elements
print(products[2])

#access
numbers= [10,20, 30,40,50]

#append
numbers.append (60)
print (numbers)

#extend
numbers.extend([80, 100, 120])
print (numbers)

#change a list element
numbers[1]=25
print (numbers)

#delete list element from last
numbers.pop()
print (numbers)

#delete element by index
numbers.pop(2)
print (numbers)

#clear list
numbers.clear()
print (numbers)

numbers.extend([100, 200, 300, 400, 500, 600])
print (numbers)

#print in reverse order
print (numbers[::-1])


numbers.extend([700, 800, 900, 1000])
print (numbers[0:7:2])
print (numbers)

#slicing
A=[10,20,30,40,50,60,70,80,90,100]
print (A[0:6:2])

#mixed list
a= [1,2,3,4,5,"Apple", "banana", "Samsumg","True","False", 10.5, 20.5, 30.5, 40.5]

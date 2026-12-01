a=6
b=5

#and 
print (a&b)

#or
print  (a |b)

#xor
print (a ^b)

#xoff: xoff  for n means -(n+1) o to 1 1 to 0
print (~(a))

## left flip
# if left flip(n<<place), the bit values(in 8 length, are shinted n places to left, and displaced bits go to the end)
#value =input *2^place
a=10 # 00001010
print (10<<2) #00010100
#result =40

#right flip: similar to left flip, difference is the value shifted to right
#result =a/2^place
#the output is floored

print (10>>2)


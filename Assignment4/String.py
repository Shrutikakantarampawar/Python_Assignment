s = "Python"
print(id(s))

s = s + "3"
print(id(s))



#Here, the first print statement will display the memory address of the original string "Python". When we concatenate "3" to the string, a new string object is created, and the second print statement will display a different memory address for the new string "Python3". This demonstrates that strings in Python are immutable, meaning that any modification to a string results in the creation of a new string object rather than altering the original one.
a = 5
print(type(a))
a = 5.5
print(type(a))
a = "Python"
print(type(a))

# Predicted Output:
#<class 'int'>
#<class 'float'>
#<class 'str'>
#Why This Happens: Unlike statically typed languages (such as C, C++, or Java) where we must declare a variable's type beforehand and cannot change it, Python uses dynamic typing. Variable types are determined automatically at runtime based on the assigned value, allowing a single variable name to point to objects of different data types over time.
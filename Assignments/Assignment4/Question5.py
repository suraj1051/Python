# Predict the output of the following code snippet:

s = "Python"
print(id(s))
s = s + "3"
print(id(s))

# the output will be different memory addresses for the two print statements because 
# strings are immutable in Python. When we concatenate "3" to the original string "Python", 
# a new string object is created, and thus it has a different memory address.
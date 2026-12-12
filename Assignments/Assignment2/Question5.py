a=10
b=10
print(id(a) == id(b))
# Its True because both a and b are pointing to the same memory location since they have 
# the same value. In Python, small integers are cached and reused, so when you assign 
# the same value to two variables, they reference the same object in memory.
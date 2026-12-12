a = 10
b = 10

print(id(a),id(b))
print("Both a and b are pointing to same memory location " \
"because they have same value and python optimizes memory " \
"usage by reusing immutable objects like integers.")

a1 = [10]
b1 = [10]
print(id(a1),id(b1))
print("Both a1 and b1 are pointing to different memory locations " \
"because they are mutable objects like lists and python creates " \
"new memory location for each object even if they have same value.")

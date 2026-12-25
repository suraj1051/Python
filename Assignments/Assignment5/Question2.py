b = bytes([65,66,67])
print(b)
# The output will be b'ABC' because the bytes() function takes an iterable of integers 
# (in this case, a list of ASCII values) and converts them into a bytes object. 
# The ASCII values 65, 66, and 67 correspond to the characters 'A', 'B', and 'C', respectively.

ba = bytearray([65,66,67])
ba[0] = 97
print(ba)

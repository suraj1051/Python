print("Enter First Number : ")
No1 = input()
# q:why input function always returns the value in string format?
# ans: Because input() function is designed to take user input as a string by default. 
# It does not automatically convert the input to any other data type, 
# so even if the user enters a number, it will be treated as a string. 
# To use the input as a number, you need to explicitly convert it using int() or float() functions.

print(type(No1))
print("Enter Second Number : ")
No2 = input()

Ans = No1 + No2
print("Addition is :",Ans)
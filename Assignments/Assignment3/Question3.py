def fun(): 
    x = 10
    print(x) 

fun() # This will print 10 , because x=10 is defined inside function scope.
print(x)  # This will raise an error because x is not defined in this scope
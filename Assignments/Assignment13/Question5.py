def DisplayGrade(Marks):
    if(Marks >= 75):
        print("Distiction")
    elif(Marks >= 60):
        print("First Class")
    elif(Marks >= 50):
        print("Second Class")
    else:
        print("Fail")

Marks = float(input("Enter a Percentage : "))
DisplayGrade(Marks)
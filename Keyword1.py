def Display(Name, Marks, Age):
    print("Students Name: ", Name)
    print("Students Marks: ", Marks)
    print("Students Age: ", Age)

def main():
    Display(Age = 34,Name = "RAHUL", Marks = 78.90)
    # Display(Name = "Suraj", Age = 31, 90.90) -> Not Allowed
    Display("Suraj", Age = 45, Marks = 90.90)

if __name__ == "__main__":
    main()
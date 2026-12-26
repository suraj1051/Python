def AreaOfCircle(radius):
    pi = 3.14
    area = pi * radius * radius
    return area

def main():
    radius = float(input("Enter the radius of the circle: "))
    area = AreaOfCircle(radius)
    print("The area of the circle is:", area)

if __name__ == "__main__":
    main()

def Area(PI = 3.14, Radius): # Error
    result = None
    result = PI * Radius * Radius
    return result


def main():
    Ans = Area(10.5)
    print(Ans)

    Ans = Area(10.5, 7.5)
    print(Ans)

    Ans = Area(PI = 7.5, Radius = 10.5)
    print(Ans)
    
if __name__ == "__main__":
    main()
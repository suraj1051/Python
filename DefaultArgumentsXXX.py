def Area(Radius = 10.5, PI = 3.14):
    result = None
    result = PI * Radius * Radius
    return result


def main():
    Ans = Area()
    print(Ans)

    Ans = Area(20.5)
    print(Ans)

    Ans = Area(20.5, 7.5)
    print(Ans)
    
if __name__ == "__main__":
    main()
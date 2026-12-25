def Area(Radius, PI):
    result = None
    result = PI * Radius * Radius
    return result


def main():
    Ans = Area(10.5, 3.14)
    print(Ans)

    Ans = Area(PI = 3.14, Radius = 10.5)
    print(Ans)

if __name__ == "__main__":
    main()
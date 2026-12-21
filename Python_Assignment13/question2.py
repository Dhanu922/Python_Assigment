#2. Write a program which accepts radius of circle and prints area of circle.
#Formula: Area = 3.14 × radius × radius
#Input: Radius = 5

def Area(radius):
    return 3.14 * radius * radius


def main():
    radius=Area(5)
    print("Area of Circle:",radius)
    


if __name__ == "__main__":
    main()
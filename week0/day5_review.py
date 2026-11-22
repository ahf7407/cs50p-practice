def main():
    # 1. cube
    n = int(input("number: "))
    print(f"{n} cubed is {cube(n)}")
    # 2. two decimal numbers
    a = float(input("first number: "))
    b = float(input("second number: "))
    z = a + b
    print(f"sum: {z:.2f}")
    # 3. full name
    name = input("full name: ")
    name = name.strip().title()
    print(f"hello, {name}")


def cube(n):
    return n * n * n


main()

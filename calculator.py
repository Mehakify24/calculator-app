"""Simple command-line calculator."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


OPERATIONS = {"+": add, "-": subtract, "*": multiply, "/": divide}


def main():
    a = float(input("First number: "))
    op = input("Operator (+ - * /): ").strip()
    b = float(input("Second number: "))
    if op not in OPERATIONS:
        print("Unknown operator")
        return
    print("Result:", OPERATIONS[op](a, b))


if __name__ == "__main__":
    main()

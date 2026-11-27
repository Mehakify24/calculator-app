"""Simple command-line calculator."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Error: cannot divide by zero")
    return a / b


OPERATIONS = {"+": add, "-": subtract, "*": multiply, "/": divide}


def main():
    a = float(input("First number: "))
    op = input("Operator (+ - * /): ").strip()
    b = float(input("Second number: "))
    if op not in OPERATIONS:
        print("Unknown operator")
        return
    try:
        print("Result:", OPERATIONS[op](a, b))
    except ValueError as err:
        print(err)


if __name__ == "__main__":
    main()

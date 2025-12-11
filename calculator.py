def calculator():
    print("Simple Calculator")
    print("Enter 'q' to quit.")

    while True:
        first = input("First number: ")
        if first == "q":
            break

        op = input("Operator (+ - * /): ")
        if op == "q":
            break

        second = input("Second number: ")
        if second == "q":
            break

        first = float(first)
        second = float(second)

        if op == "+":
            print("Result:", first + second)
        elif op == "-":
            print("Result:", first - second)
        elif op == "*":
            print("Result:", first * second)
        elif op == "/":
            print("Result:", first / second)
        else:
            print("Invalid operator.")


if __name__ == "__main__":
    calculator()


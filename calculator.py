# Uses: while loop, match-case, break, continue
while True:
    op = input("Choose +, -, *, / or q to quit: ")
    if op == "q":
        break
    if op not in ("+", "-", "*", "/"):
        print("Invalid choice")
        continue

    a = float(input("First number: "))
    b = float(input("Second number: "))

    match op:
        case "+":
            print("Result:", a + b)
        case "-":
            print("Result:", a - b)
        case "*":
            print("Result:", a * b)
        case "/":
            if b == 0:
                print("Cannot divide by zero")
            else:
                print("Result:", a / b)
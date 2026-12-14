# Uses: while loop, match-case, nested loops, break
while True:
    print("\n1. Triangle  2. Times table  3. Exit")
    choice = input("Choice: ")

    match choice:
        case "1":
            for row in range(1, 6):
                for col in range(row):
                    print("*", end="")
                print()
        case "2":
            for i in range(1, 6):
                for j in range(1, 6):
                    print(f"{i * j:4}", end="")
                print()
        case "3":
            break
            
        case _:
            print("Invalid choice")
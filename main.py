print("Hello Aniket 🚀")
print("=="*20)
print("SMART CALCULATOR")
print("=="*20)

# 🔹 Load history from file
history = []
try:
    with open("history.txt", "r") as file:
        for line in file:
            history.append(line.strip())
except:
    history = []

while True:
    print("\n+ , - , * , /")
    print("5. History   6. Exit")

    choice = input("Enter your choice: ")

    # 🔹 Show history
    if choice == "5":
        print("\n--- HISTORY ---")
        if not history:
            print("No history yet")
        else:
            for i, item in enumerate(history, start=1):
                print(f"{i}. {item}")
        continue

    # 🔹 Exit
    if choice == "6":
        print("Exiting...")
        break

    # 🔹 Take numbers safely
    try:
        a = float(input("Enter num1: "))
        b = float(input("Enter num2: "))
    except:
        print("Invalid input! Try again.")
        continue

    # 🔹 Perform calculation
    if choice == "+":
        result = a + b
        record = f"{a} + {b} = {result}"

    elif choice == "-":
        result = a - b
        record = f"{a} - {b} = {result}"

    elif choice == "*":
        result = a * b
        record = f"{a} * {b} = {result}"

    elif choice == "/":
        if b == 0:
            print("Can't divide by zero")
            continue
        result = a / b
        record = f"{a} / {b} = {result}"

    else:
        print("Invalid choice")
        continue

    # 🔹 Save to history list
    history.append(record)

    # 🔹 Save to file
    with open("history.txt", "a") as file:
        file.write(record + "\n")

    # 🔹 Print result
    print("Result:", result)
# ---------------- PRINT STATEMENTS ----------------
def print_ex():
    while True:
        print("\n----- PRINT STATEMENTS -----")
        print("1. Basic Print")
        print("2. Multiple Print Statements")
        print("3. Printing with Special Characters")
        print("0. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n--- Basic Print ---")
            print("helow world")
            print("Welcome to Python Programming! welcome to hell! ")
            print("This is my ITCS102 Final Project.")

        elif choice == "2":
            print("\n--- Multiple Print Statements ---")
            print("Name: Student")
            print("Course: ITCS102")
            print("Subject: Fundamentals of Computer Programming")

        elif choice == "3":
            print("\n--- Special Characters ---")
            print("Hello\nWorld")
            print("Python\tProgramming")
            print("I am learning \"Python\".")

        elif choice == "0":
            return

        else:
            print("Invalid choice. Please try again.")

        print("\n""---returning to menu---")

# ---------------- VARIABLES ----------------

def variable_ex():
    while True:
        print("\n----- VARIABLES -----")
        print("1. Personal Information")
        print("2. Different Data Types")
        print("3. Changing Variable Values")
        print("0. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n--- Personal Information ---")
            name = "Alex"
            age = 18
            course = "ITCS102"

            print("Name:", name)
            print("Age:", age)
            print("Course:", course)

        elif choice == "2":
            print("\n--- Data Types ---")
            name = "Juan"
            age = 18
            height = 1.65
            is_student = True

            print("Name:", name, "| Type:", type(name))
            print("Age:", age, "| Type:", type(age))
            print("Height:", height, "| Type:", type(height))
            print("Student:", is_student, "| Type:", type(is_student))

        elif choice == "3":
            print("\n--- Changing Values ---")
            score = 85
            print("Original score:", score)

            score = 95
            print("Updated score:", score)

        elif choice == "0":
            return

        else:
            print("Invalid choice. Please try again.")

        print("\n""---returning to menu---")


# ---------------- OPERATORS ----------------

def operator_ex():
    while True:
        print("\n----- OPERATORS -----")
        print("1. Arithmetic Operators")
        print("2. Comparison Operators")
        print("3. Logical Operators")
        print("0. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n--- Arithmetic Operators ---")
            a = 10
            b = 3

            print("Addition:", a + b)
            print("Subtraction:", a - b)
            print("Multiplication:", a * b)
            print("Division:", a / b)
            print("Floor Division:", a // b)
            print("Modulus:", a % b)
            print("Exponent:", a ** b)

        elif choice == "2":
            print("\n--- Comparison Operators ---")
            a = 10
            b = 5

            print("10 == 5:", a == b)
            print("10 != 5:", a != b)
            print("10 > 5:", a > b)
            print("10 < 5:", a < b)
            print("10 >= 5:", a >= b)
            print("10 <= 5:", a <= b)

        elif choice == "3":
            print("\n--- Logical Operators ---")
            age = 18
            has_id = True

            print("Age is 18:", age == 18)
            print("Has ID:", has_id)
            print("AND:", age >= 18 and has_id)
            print("OR:", age >= 18 or has_id)
            print("NOT:", not has_id)

        elif choice == "0":
            return

        else:
            print("Invalid choice. Please try again.")

        print("\n""---returning to menu---")


# ---------------- CONDITIONALS ----------------

def conditional_ex():
    while True:
        print("\n----- CONDITIONALS -----")
        print("1. Pass or Fail")
        print("2. Positive, Negative, or Zero")
        print("3. Age Classification")
        print("0. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n--- Pass or Fail ---")
            score = int(input("Enter your score: "))

            if score >= 75:
                print("Result: PASSED")
            else:
                print("Result: FAILED")

        elif choice == "2":
            print("\n--- Number Checker ---")
            number = int(input("Enter a number: "))

            if number > 0:
                print("The number is positive.")
            elif number < 0:
                print("The number is negative.")
            else:
                print("The number is zero.")

        elif choice == "3":
            print("\n--- Age Classification ---")
            age = int(input("Enter your age: "))

            if age < 13:
                print("You are a child.")
            elif age < 20:
                print("You are a teenager.")
            else:
                print("You are an adult.")

        elif choice == "0":
            return

        else:
            print("Invalid choice. Please try again.")

        print("\n""---returning to menu---")


# ---------------- LOOPS ----------------

def loop_ex():
    while True:
        print("\n----- LOOPS -----")
        print("1. For Loop")
        print("2. While Loop")
        print("3. Countdown")
        print("0. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n--- For Loop ---")
            for number in range(1, 6):
                print("Number:", number)

        elif choice == "2":
            print("\n--- While Loop ---")
            count = 1

            while count <= 5:
                print("Count:", count)
                count += 1

        elif choice == "3":
            print("\n--- Countdown ---")
            for number in range(5, 0, -1):
                print(number)

            print("Blast off!")

        elif choice == "0":
            return

        else:
            print("Invalid choice. Please try again.")

        print("\n""---returning to menu---")


# ---------------- LISTS ----------------

def list_ex():
    while True:
        print("\n----- LISTS ----")
        print("1. Display a List")
        print("2. Add Items to a List")
        print("3. Remove an Item")
        print("0. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n--- Display a List ---")
            fruits = ["Apple", "Banana", "Mango", "Orange"]

            print("Fruits:", fruits)
            print("First fruit:", fruits[0])
            print("Last fruit:", fruits[-1])

        elif choice == "2":
            print("\n--- Add Items ---")
            fruits = ["Apple", "Banana"]
            print("Original list:", fruits)

            fruits.append("Mango")
            fruits.append("Orange")

            print("Updated list:", fruits)

        elif choice == "3":
            print("\n--- Remove Items ---")
            fruits = ["Apple", "Banana", "Mango"]
            print("Original list:", fruits)

            fruits.remove("Banana")
            print("After removing Banana:", fruits)

        elif choice == "0":
            return

        else:
            print("Invalid choice. Please try again.")

        print("\n""---returning to menu---")


# ---------------- FUNCTIONS ----------------

def greet_user():
    name = input("Enter your name: ")
    print("Hello,", name, "! Welcome to Python.")


def add_numbers():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Sum:", a + b)


def show_function_message():
    print("A function is a reusable block of code.")
    print("It helps organize a program and avoid repeating code.")


def function_ex():
    while True:
        print("\n----- FUNCTIONS -----")
        print("1. Greeting Function")
        print("2. Addition Function")
        print("3. Function Explanation")
        print("0. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n--- Greeting Function ---")
            greet_user()

        elif choice == "2":
            print("\n--- Addition Function ---")
            add_numbers()

        elif choice == "3":
            print("\n--- Function Explanation ---")
            show_function_message()

        elif choice == "0":
            return

        else:
            print("Invalid choice. Please try again.")

        print("\n""---returning to menu---")

# ---------------- MAIN MENU ----------------

def main():
    while True:
        print("\n______________________________________")
        print(" ITCS102: PYTHON FUNDAMENTALS")
        print(" INTERACTIVE MENU PROGRAM")
        print("______________________________________")
        print("1. Print Statements")
        print("2. Variables")
        print("3. Operators")
        print("4. Conditionals")
        print("5. Loops")
        print("6. Lists")
        print("7. Functions")
        print("8. Exit")
        print("______________________________________")

        choice = input("Select a topic (1-8): ")

        if choice == "1":
            print_ex()

        elif choice == "2":
            variable_ex()

        elif choice == "3":
            operator_ex()

        elif choice == "4":
            conditional_ex()

        elif choice == "5":
            loop_ex()

        elif choice == "6":
            list_ex()

        elif choice == "7":
            function_ex()

        elif choice == "8":
            print("\nThank you and i hope you learn all of the topic i put here")
            print("Keep practicing and learning Python! you will not regret it soon")
            break

        else:
            print("\nInvalid choice!!!!! Please select from 1 to 9.")


# Start the program
main()

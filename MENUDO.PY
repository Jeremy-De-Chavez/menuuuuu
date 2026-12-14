def print_part():
    while True:
        print("\n----- PRINT STATEMENTS -----")
        print("1. Basic Print")
        print("2. Multiple Print Statements")
        print("3. Special Characters")
        print("0. Return to Main Menu")
        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n--- Basic Print ---")
            print("Hello world")
            print("Welcome to Python Programming!")
            print("This is my ITCS102 Final Project.")
        elif choice == "2":
            print("\n--- Multiple Print Statements ---")
            print("Name: Student")
            print("Course: BSIT")
            print("Subject: Fundamentals of Computer Programming")
        elif choice == "3":
            print("\n--- Special Characters ---")
            print("Hello\nWorld")
            print("Python\tProgramming")
            print('I am learning "Python".')
        elif choice == "0":
            return
        else:
            print("Invalid choice. Please try again.")

        print("\n--- Returning to menu ---")

# VARIABLES

def variable_part():
    while True:
        print("\n----- VARIABLES -----")
        print("1. Integer")
        print("2. Float and other data types")
        print("3. Boolean")
        print("0. Return to Main Menu")
        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n--- Personal Info ---")
            name = "Jeremy"
            age = 18
            course = "BSIT"
            print("Name:", name)
            print("Age:", age)
            print("Course:", course)
        elif choice == "2":
            print("\n--- Data Types ---")
            name = "christine"
            age = 18
            height = 1.65
            is_student = True
            print("Name:", name, "| Type:", type(name))
            print("Age:", age, "| Type:", type(age))
            print("Height:", height, "| Type:", type(height))
            print("Student:", is_student, "| Type:", type(is_student))
        elif choice == "3":
            print("\n--- Boolean ---")
            print("Boolean can be True or False.")
            print("Example: is_hot = True and/or is_cold False")
            print("if you use -AND- its only True if both are True")
            print("if you use -OR- if at least one is True its True")
        elif choice == "0":
            return
        else:
            print("Invalid choice. Please try again.")

        print("\n--- Returning to menu ---")

# OPERATORS

def operator_part():
    while True:
        print("\n----- OPERATORS -----")
        print("1. Arithmetic")
        print("2. Comparison")
        print("3. Logical")
        print("0. Return to Main Menu")
        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n--- Arithmetic Operators ---")
            a = 6
            b = 7
            print("Addition:", a + b)
            print("Subtraction:", a - b)
            print("Multiplication:", a * b)
            print("Division:", a / b)
            print("Floor Division:", a // b)
            print("Modulus:", a % b)
            print("Exponent:", a ** b)
        elif choice == "2":
            print("\n--- Comparison Operators ---")
            a = 7
            b = 6
            print("a == b:", a == b)
            print("a != b:", a != b)
            print("a > b:", a > b)
            print("a < b:", a < b)
            print("a >= b:", a >= b)
            print("a <= b:", a <= b)
        elif choice == "3":
            print("\n--- Logical Operators ---")
            age = 18
            has_id = True
            print("Age is 18:", age == 18)
            print("Has ID:", has_id)
            print("Both are true:", age >= 18 and has_id)
            print("At least one is true:", age >= 18 or has_id)
            print("NOT has ID:", not has_id)
        elif choice == "0":
            return
        else:
            print("Invalid choice. Please try again.")

        print("\n--- Returning to menu ---")

# CONDITIONALS

def conditional_part():
    while True:
        print("\n----- CONDITIONALS -----")
        print("1. Pass or Fail")
        print("2. Positive, Negative, or Zero")
        print("3. Age ")
        print("0. Return to Main Menu")
        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n--- Pasado or Bawi Next Sem ---")
            score = int(input("Enter your score: "))
            if score >= 60:
                print("Result: Pasadooooo")
            else:
                print("Result: Bawi next sem")
        elif choice == "2":
            print("\n--- Number Checker ---")
            number = int(input("Enter a number: "))
            if number > 0:
                print("Your number is positive.")
            elif number < 0:
                print("Your number is negative.")
            else:
                print("Your number is zero.")
        elif choice == "3":
            print("\n--- Age ---")
            age = int(input("Enter your age: "))
            if age < 13:
                print("Bata ka pa baby.")
            elif age < 20:
                print("Binata ka na otuy.")
            else:
                print("Adult ka na, pwede na magka pamilya.")
        elif choice == "0":
            return
        else:
            print("Invalid choice. Please try again.")

        print("\n--- Returning to menu ---")

# LOOPS

def loop_part():
    while True:
        print("\n----- LOOPS -----")
        print("1. For Loop")
        print("2. While Loop")
        print("3. Countdown")
        print("0. Return to Main Menu")
        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n--- For Loop ---")
            for row in range(1, 6):
                print("Number:", row)
        elif choice == "2":
            print("\n--- While Loop ---")
            count = 1
            while count <= 5:
                print("Count:", count)
                count = count + 1
        elif choice == "3":
            print("\n--- Countdown ---")
            for number in range(5, 0, -1):
                print(number)
            print("BOOM! BAGSAK")
        elif choice == "0":
            return
        else:
            print("Invalid choice. Please try again.")

        print("\n--- Returning to menu ---")

# LISTS

def list_part():
    while True:
        print("\n----- LISTS -----")
        print("1. Display a List")
        print("2. Add Items to a List")
        print("3. Remove an Item")
        print("0. Return to Main Menu")
        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n--- Display a List ---")
            ulam = ["adobo", "sinigang", "prito", "inihaw"]
            print("Ulam:", ulam)
            print("First ulam:", ulam[0])
            print("Last ulam:", ulam[3])
        elif choice == "2":
            print("\n--- Add Items ---")
            ulam = ["adobo", "sinigang"]
            print("Original list:", ulam)
            ulam.append("prito")
            ulam.append("inihaw")
            print("Updated list:", ulam)
        elif choice == "3":
            print("\n--- Remove Items ---")
            ulam = ["adobo", "sinigang", "prito"]
            print("Original list:", ulam)
            ulam.remove("sinigang")
            print("After removing sinigang:", ulam)
        elif choice == "0":
            return
        else:
            print("Invalid choice. Please try again.")

        print("\n--- Returning to menu ---")

# FUNCTIONS

def greet_user():
    name = input("Enter your name: ")
    print("Hello busing!!!!!,", name, "! Welcome to Python.")
def add_numbers():
    a = float(input("Enter any number: "))
    b = float(input("Enter the second number: "))
    print("Sum of your numbers is:", a + b)
def show_function_message():
    print(" ________________________________________")
    print("| A function is a reusable block of code.|")
    print("| It helps organize a program and avoid  |")
    print("| repeating the same code again.         |")
    print("|________________________________________|")
def function_part():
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
            print("1, 2, 3, or 0 lang. Please try again.")
        print("\n--- Returning to menu ---")


# MAIN MENU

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
            print_part()
        elif choice == "2":
            variable_part()
        elif choice == "3":
            operator_part()
        elif choice == "4":
            conditional_part()
        elif choice == "5":
            loop_part()
        elif choice == "6":
            list_part()
        elif choice == "7":
            function_part()
        elif choice == "8":
            print(" ______________________________________________")
            print("| Thank you and I hope you learned the topics! |")
            print("| Keep practicing Python, you will get better! |")
            print("|______________________________________________|")
            break
        else:
            print("Invalid choice! Please select from 1 to 8.")


# Start the program
main()













Name = str(input("\nWhat is your full name? "))
Section = str(input("What is your Section? "))


def print_part():
    while True:
        print("\n----- PRINT STATEMENTS -----")
        print("1. Basic Print")
        print("2. Multiple Print Statements")
        print("3. New line and New Tab")
        print("0. Return to Main Menu")
        choice = input("Enter your choice: ")

        if choice == "1":
            print("____________________________________")
            print("--- Basic Print ---")
            print("Hello world")
            print("Welcome to Python Programming!")
            print("This is my ITCS102 Final Project.")
            print("____________________________________")
        elif choice == "2":
            print(" _______________________________________________")
            print("--- Multiple Print Statements ---")
            print("Name: Student")
            print("Course: BSIT")
            print("Subject: Fundamentals of Computer Programming")
            print("________________________________________________")
        elif choice == "3":
            print("___________________________________")
            print("--- New line and New Tab ---")
            print("Hello\nWorld")
            print("Python\tProgramming")
            print("___________________________________")
        elif choice == "0":
            return
        else:
            print("Invalid choice. Please try again.")

        print("----- Returning to Menu!! --------")

# VARIABLES

def variable_part():
    while True:
        print("\n----- VARIABLES -----")
        print("1. Integer")
        print("2. Float and other data types")
        print("3. Boolean")
        print("0. Return to Main Menu")
        
        choice = input("Enter your choice: ")

        if choice == "1":
            print("___________________________________")
            print("--- Personal Info ---")              
            name = "Jeremy"
            age = 18
            course = "BSIT"
            print("Name:", name)
            print("Age:", age)
            print("Course:", course)
            print("___________________________________")
        elif choice == "2":
            print("_____________________________________________________")
            print("\n--- Data Types ---")
            name = "christine"
            age = 18
            height = 1.65
            is_student = True
            print("Name:", name, "| Type:", type(name))
            print("Age:", age, "| Type:", type(age))
            print("Height:", height, "| Type:", type(height))
            print("Student:", is_student, "| Type:", type(is_student))
            print("_____________________________________________________")
        elif choice == "3":
            print("_____________________________________________________")
            print("\n--- Boolean ---")
            print("Boolean can be True or False.")
            print("Example: is_hot = True and/or is_cold False")
            print("if you use -AND- its only True if both are True")
            print("if you use -OR- if at least one is True its True")
            print("_____________________________________________________")
        elif choice == "0":
            return
        else:
            print("Invalid choice. Please try again.")

        print("----- Returning to Menu!! --------")

# OPERATORS

def operator_part():
    while True:
        print("\n----- OPERATORS -----")
        print("1. Arithmetic")
        print("2. Comparison")
        print("3. or/and/not")
        print("0. Return to Main Menu")
        choice = input("Enter your choice: ")

        if choice == "1":
            print("_______________________________________________")
            print("\n--- Arithmetic Operators ---")
            a = 6
            b = 7
            print("Addition:", a + b)
            print("Subtraction:", a - b)
            print("Multiplication:", a * b)
            print("Division:", a / b)
            print("Floor Division:", a // b)
            print("Modulus:", a % b)
            print("Exponent:", a ** b)
            print("_______________________________________________")
        elif choice == "2":
            print("_______________________________________________")
            print("\n--- Comparison Operators ---")
            a = 7
            b = 6
            print("a == b:", a == b)
            print("a != b:", a != b)
            print("a > b:", a > b)
            print("a < b:", a < b)
            print("a >= b:", a >= b)
            print("a <= b:", a <= b)
            print("_______________________________________________")
        elif choice == "3":
            print("_______________________________________________")
            print("\n--- or/and/not ---")
            age = 18
            has_id = True
            print("Age is 18:", age == 18)
            print("Has ID:", has_id)
            print("Both are true:", age >= 18 and has_id)
            print("At least one is true:", age >= 18 or has_id)
            print("NOT has ID:", not has_id)
            print("_______________________________________________")
        elif choice == "0":
            return
        else:
            print("Invalid choice. Please try again.")

        print("----- Returning to Menu!! --------")

# CONDITIONALS

def conditional_part():
    while True:
        print("\n----- CONDITIONALS -----")
        print("1. Pass or Fail")
        print("2. Positive, Negative, or Zero")
        print("3. Age ")
        print("0. Return to Main Menu")
        choice = input("Enter your choice: ")

        if choice == "1":
            print("_______________________________________________")
            print("\n--- Pasado or Bawi Next Sem ---")
            score = int(input("Enter your score: "))
            if score >= 60:
                print("Result: Pasadooooo")
                print("_______________________________________________")
            else:
                print("Result: Bawi next sem")
                print("_______________________________________________")
        elif choice == "2":
            print("_______________________________________________")
            print("\n--- Number Checker ---")
            number = int(input("Enter a number: "))
            if number > 0:
                print("Your number is positive.")
                print("_______________________________________________")
            elif number < 0:
                print("Your number is negative.")
                print("_______________________________________________")
            else:
                print("Your number is zero.")
                print("_______________________________________________")
        elif choice == "3":
            print("_______________________________________________")
            print("\n--- Age ---")
            age = int(input("Enter your age: "))
            if age < 13:
                print("Bata ka pa baby.")
                print("_______________________________________________")
            elif age < 20:
                print("Binata ka na otuy.")
                print("_______________________________________________")
            else:
                print("Adult ka na, pwede na magka pamilya.")
                print("_______________________________________________")
        elif choice == "0":
            return
        else:
            print("Invalid choice. Please try again.")

        print("----- Returning to Menu!! --------")
# LOOPS

def loop_part():
    while True:
        print("\n----- LOOPS -----")
        print("1. For Loop")
        print("2. While Loop")
        print("3. break/continue")
        print("4. Countdown")
        print("0. Return to Main Menu")
        choice = input("Enter your choice: ")

        if choice == "1":
            print("_________________________________")
            print("\n--- For Loop ---")
            for row in range(1, 6):
                print("Number:", row)
        elif choice == "2":
            print("_________________________________")
            print("\n--- While Loop ---")
            count = 1
            while count <= 5:
                print("Count:", count)
                count = count + 1
        elif choice == "3":
            print("_____________________________________________")
            print("\n---While loop with break and continue---")
            isSigma = True
            while isSigma == True:
                x = input("Is Jeremy a mogger? True/False ---> ")
                if x == "True":
                    print("Sigma sigma boy!!")
                    continue
                else:
                    break
        elif choice == "4":
            print("_________________________________")
            print("\n--- Countdown ---")
            for number in range(5, 0, -1):
                print(number)
            print("BOOM! BAGSAK")
            print("_________________________________")
        elif choice == "0":
            return
        else:
            print("Invalid choice. Please try again.")

        print("----- Returning to Menu!! --------")

# LISTS

def list_part():
    while True:
        print("\n----- LISTS -----")
        print("1. Display a List")
        print("2. Add Items to a List")
        print("3. Remove an Item")
        print("0. Return to Main Menu")
        choice = input("Enter your choice: ")

        if choice == "1":
            print("_________________________________________")
            print("\n--- Display a List ---")
            ulam = ["adobo", "sinigang", "prito", "inihaw"]
            print("Ulam:", ulam)
            print("First ulam:", ulam[0])
            print("Last ulam:", ulam[3])
            print("_________________________________________")
        elif choice == "2":
            print("_________________________________________")
            print("\n--- Add Items ---")
            ulam = ["adobo", "sinigang"]
            print("Original list:", ulam)
            ulam.append("prito")
            ulam.append("inihaw")
            print("Updated list:", ulam)
            print("_________________________________________")
        elif choice == "3":
            print("_________________________________________")
            print("\n--- Remove Items ---")
            ulam = ["adobo", "sinigang", "prito"]
            print("Original list:", ulam)
            ulam.remove("sinigang")
            print("After removing sinigang:", ulam)
            print("_________________________________________")
        elif choice == "0":
            return
        else:
            print("Invalid choice. Please try again.")

        print("----- Returning to Menu!! --------")

# FUNCTIONS

def greet_user():
    name = input("Enter your name: ")
    print("Hello busing!!!!!,", name, "! Welcome to my menu program.")
def add_numbers():
    a = float(input("Enter any number: "))
    b = float(input("Enter the second number: "))
    print("Sum of your numbers is:", a + b)
def show_function_message():
    print(" ________________________________________")
    print("| A function is a reusable block of code.|")
    print("| It helps organize a program and avoid  |")
    print("| repeating the same code again.         |")
    print("|________________________________________|")
def function_part():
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
            print("1, 2, 3, or 0 lang. Please try again.")
        print("----- Returning to Menu!! --------")


# MAIN MENU

def main():
    while True:
        print("______________________________________")
        print("\nWelcome to my menu! \n",Name,"\nSection: ",Section)
        print("______________________________________")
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
            print_part()
        elif choice == "2":
            variable_part()
        elif choice == "3":
            operator_part()
        elif choice == "4":
            conditional_part()
        elif choice == "5":
            loop_part()
        elif choice == "6":
            list_part()
        elif choice == "7":
            function_part()
        elif choice == "8":
            print(" ______________________________________________")
            print("| Thank you and I hope you learned the topics! |")
            print("| Keep practicing Python, you will get better! |")
            print("|______________________________________________|")
            break
        else:
            print("Invalid choice! Please select from 1 to 8.")


# Start the program
main()


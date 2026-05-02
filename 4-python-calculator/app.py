from functions import add, subtract, multiply, divide, get_number_input, print_menu

try:
    print("Welcome to simple calculator!")

    while True:
        print_menu()
        # Get user choice
        choice = input("Enter your choice (1-5): ")

        if choice == "5":
            print("Thank you for using simple calculator. Goodbye!")
            break
        if choice not in ['1', '2', '3', '4']:
            print("Invalid choice. Please enter a number between 1 and 5")
            continue

        # user inputs
        num1 = get_number_input('Enter first number: ')
        num2 = get_number_input('Enter second number: ')
        result = None
        operator = None

        try:
            if choice == '1':
                result = add(num1, num2)
                operator = "+"
            elif choice == '2':
                result = subtract(num1, num2)
                operator = "-"
            elif choice == '3':
                result = multiply(num1, num2)
                operator = '*'
            elif choice == '4':
                result = divide(num1, num2)
                operator = '/'

            print(f"Result: {num1} {operator} {num2} = {result}")

        except ValueError as e:
            print(f'Error: {e}')
        except Exception as e:
            print(f"an unexpected error occured: {e}")
   
except KeyboardInterrupt:
    print("\nProgram interrupted. Exiting...")
    
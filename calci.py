from colorama import Fore, Style

def calci():
    print(Fore.YELLOW + "Welcome to the Calculator Program!" + Style.RESET_ALL)
    print(Fore.YELLOW + "Please type your operation of your choice:" + Style.RESET_ALL)
    print(Fore.GREEN + "For Addition type '+'" + Fore.RESET)
    print(Fore.GREEN + "For Multiplication type 'x'" + Fore.RESET)
    print(Fore.GREEN + "For Division type '/'" + Fore.RESET)
    print(Fore.GREEN + "For Subtraction type '-'" + Fore.RESET)
    
    # User selected operation
    user_operation = input("Please enter your choice: ")

    if user_operation in ['+', 'x', '/', '-']:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        
        if user_operation == '+':
            print(f"The result of {num1} + {num2} is {num1 + num2}")
        elif user_operation == '-':
            print(f"The result of {num1} - {num2} is {num1 - num2}")
        elif user_operation == 'x':
            print(f"The result of {num1} * {num2} is {num1 * num2}")
        elif user_operation == '/':
            if num2 != 0:
                print(f"The result of {num1} / {num2} is {num1 / num2}")
            else:
                print(Fore.RED + "Error!! Divisor cannot be Zero.\nPlease correct the denominator..." + Fore.RESET)
    else:
        print(Fore.RED + "Invalid input, please choose a valid user_operation." + Fore.RESET)



if __name__ == "__main__":
    calci()
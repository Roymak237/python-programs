import math

def calculator():
    print("Scientific Calculator")
    print("Select operation:")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    print("5. Power (^)")
    print("6. Square Root (sqrt)")
    print("7. Log base 10 (log)")
    print("8. Natural Log (ln)")
    print("9. Sine (sin)")
    print("10. Cosine (cos)")
    print("11. Tangent (tan)")
    
    choice = input("Enter choice (1-11): ")

    try:
        if choice in ('1', '2', '3', '4', '5'):
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == '1':
                result = num1 + num2
            elif choice == '2':
                result = num1 - num2
            elif choice == '3':
                result = num1 * num2
            elif choice == '4':
                if num2 == 0:
                    print("Error: Division by zero")
                    return
                result = num1 / num2
            elif choice == '5':
                result = num1 ** num2

            print("Result:", result)

        elif choice == '6':  # sqrt
            num = float(input("Enter number: "))
            if num < 0:
                print("Error: Cannot take sqrt of negative number")
                return
            result = math.sqrt(num)
            print("Result:", result)

        elif choice == '7':  # log base 10
            num = float(input("Enter number: "))
            if num <= 0:
                print("Error: Log undefined for zero or negative")
                return
            result = math.log10(num)
            print("Result:", result)

        elif choice == '8':  # natural log
            num = float(input("Enter number: "))
            if num <= 0:
                print("Error: Log undefined for zero or negative")
                return
            result = math.log(num)
            print("Result:", result)

        elif choice == '9':  # sin
            angle = float(input("Enter angle in degrees: "))
            result = math.sin(math.radians(angle))
            print("Result:", result)

        elif choice == '10':  # cos
            angle = float(input("Enter angle in degrees: "))
            result = math.cos(math.radians(angle))
            print("Result:", result)

        elif choice == '11':  # tan
            angle = float(input("Enter angle in degrees: "))
            result = math.tan(math.radians(angle))
            print("Result:", result)

        else:
            print("Invalid input")
    except ValueError:
        print("Invalid number input")

calculator()

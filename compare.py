while True:
    print("\nWelcome! Let's compare two numbers.\n")

    try:
        first_number = float(input("Enter the first number: "))
        second_number = float(input("Enter the second number: "))
    except ValueError:
        print("\nThats not a number! try something else.")
        cont = input("Do you still want to try comparing numbers? (yes/no): ").strip().lower()
        if cont != 'yes':
            print("Alright, lets rockhj!")
            break
        else:
            continue  # Restart the loop

    print("\nComparing the numbers...\n")

    if first_number > second_number:
        print(f"{first_number} is greater than {second_number}.")
    elif first_number < second_number:
        print(f"{first_number} is less than {second_number}.")
    else:
        print(f"Both numbers are equal: {first_number} = {second_number}")

#ask the user if he/she still wants to compare
    cont= input("\nWould you like to compare another pair of numbers? (yes/no): ").strip().lower()
    if cont!= 'yes':
        print("Thanks for using my number comparer. Now get the fuck out!")
        break


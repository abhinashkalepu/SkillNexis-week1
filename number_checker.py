def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"


def check_prime(number):
    if number <= 1:
        return False

    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False

    return True


while True:
    try:
        number = int(input("Enter a positive integer: "))

        if number <= 0:
            print("Invalid input! Enter a positive number.")
            continue

        print("Number:", number)
        print("Even/Odd:", check_even_odd(number))

        if check_prime(number):
            print("Prime Number: Yes")
        else:
            print("Prime Number: No")

        break

    except ValueError:
        print("Invalid input! Please enter an integer.")
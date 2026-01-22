from generator import run_password_generation


def main():
    try:
        user_input = input("Enter the password length: ")
        length = int(user_input)
    except ValueError:
        print("Error: Please enter a valid integer.")
        return

    if length < 4:
        print("Error: Length must be at least 4 to satisfy all criteria.")
        return

    # Main entry point into the system
    run_password_generation(length)


if __name__ == "__main__":
    main()

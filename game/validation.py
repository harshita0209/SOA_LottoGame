# Validate user input
def validate_input(user_num):
    if not user_num.isdigit() or int(user_num) < 1 or int(user_num) > 6:
        print("Invalid input. Please enter a whole number between 1 and 6.")
        return False
    return True


calculation_to_hours = 24
name_of_unit = "hours"


def days_to_units(num_of_days):
    return f"{num_of_days} days are {num_of_days * calculation_to_hours} {name_of_unit}"


def validate_and_execute():
    try:
        user_input_number = int(user_input)
        if user_input_number > 0:
            calculated_value = days_to_units(user_input_number)
            print(calculated_value)
        elif user_input_number == 0:
            print("You entered a 0, please put a valid positive number")
        else:
            print("You entered a negative number! -Please enter a positive integer!")
    except ValueError:
        print("Invalid input!!!!!")


user_input = ""
while user_input != "exit":
    user_input = input("Hey user, enter number of days to convert to hours!")
    validate_and_execute()
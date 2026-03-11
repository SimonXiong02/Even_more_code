def format_name(f_name, l_name):
    """Its going to take a first and last name to return it"""
    # if f_name == "" or l_name == "":
    #     return "You did not provide valid inputs"
    formated_f_name = f_name.title()
    formated_l_name = l_name.title()
    return f"Result: {formated_f_name} {formated_l_name}"
    # print("This got printed")

formatted_name = format_name(f_name="noob1234", l_name="NOOB1234")

length = len(formatted_name)


# print(format_name(input("What is your first name?: "), input("What is your last name?: ")))


def is_leap_year(year):
    # Write your code here.
    # Don't change the function name.
    if year % 4 == 0:
        if year % 100 == 0:
            if year % 400 == 0:
                return True
            else:
                return False
        else:
            return True
    else:
        return False

# print(is_leap_year(2025))
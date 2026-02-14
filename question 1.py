"""
Question 1: String Functions

1. Takes first_name and last_name from the user
2. Passes them to fullname function
3. Passes the result to string_alternative function
4. Prints full name and alternate characters
"""
def fullname(first, last):
    """
    Combines first_name and last_name into full_name
    Returns--str: full_name
    """
    full_name = first + " " + last # + concatenates strings( here 3 strings are added 1. first name, 2 space, 3 last name)
    return full_name
def string_alternative(full_name):
    """
    Returns every alternate character of full_name
    Returns string with alternate characters
    """
    altCh = "" #an empty string that will store all the alternate characters
    for i in range(0, len(full_name), 2): # Loop through the string, jumping 2 steps each time, so i will have 0, 2, 4 etc
        altCh += full_name[i] #+= appends that character to the string altCh
    return altCh
def main():
    """
    Main function to take input and display output
    """
    first = input("Enter your first name: ")
    last = input("Enter your last name: ")

    full_name = fullname(first, last)
    altCh = string_alternative(full_name)

    print("Full Name:", full_name)
    print("Alternate characters of full name:", altCh)

if __name__ == "__main__":
    main()

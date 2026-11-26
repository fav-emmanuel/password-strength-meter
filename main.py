def check_password_strength(password):
    """
    Check the strength of a given password.

    Parameters:
    password (str): The password to be checked.

    Returns:
    str: A message indicating the strength of the password.
    """
    if len(password) < 8:
        return "Weak: Password must be at least 8 characters long."
    
    if not any(char.isdigit() for char in password):
        return "Weak: Password must contain at least one digit."
    
    if not any(char.isupper() for char in password):
        return "Weak: Password must contain at least one uppercase letter."
    
    if not any(char.islower() for char in password):
        return "Weak: Password must contain at least one lowercase letter."
    
    if not any(char in "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~" for char in password):
        return "Weak: Password must contain at least one special character."

    return "Strong: Your password is secure"
    
user_input = input("Enter a password to test: ")
print(check_password_strength(user_input))

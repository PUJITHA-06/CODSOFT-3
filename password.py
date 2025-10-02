# A simple password generator that creates a random password of a specified length.

import random
import string

def generate_password(length):
    """
    Generates a random password of a given length.
    
    The password includes a mix of uppercase letters, lowercase letters,
    digits, and special characters.
    
    Args:
        length (int): The desired length of the password.
        
    Returns:
        str: The generated password.
    """
    # Define the characters to use for the password
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Generate the password using a list comprehension and random.choice
    password = ''.join(random.choice(characters) for _ in range(length))
    
    return password

def main():
    """Main function to run the password generator program."""
    print("Welcome to the Password Generator!")
    
    while True:
        try:
            # Prompt the user for the desired password length
            length_str = input("Enter the desired password length (or 'exit' to quit): ")
            
            if length_str.lower() == 'exit':
                print("Exiting the password generator. Goodbye!")
                break
                
            length = int(length_str)
            
            # Check if the length is a positive number
            if length <= 0:
                print("Password length must be a positive number.")
                continue
                
            # Generate the password
            new_password = generate_password(length)
            
            # Display the generated password
            print(f"Your generated password is: {new_password}")
            
        except ValueError:
            print("Invalid input. Please enter a valid number.")

if __name__ == "__main__":
    main()

import re

# Function needed to validate the data
def validate_data():
    """Simple data validation using regex patterns"""

    # Define regex patterns
    patterns = {
        'email': r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
,
        'url': r'^https?:\/\/(www\.)?[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(\/\S*)?'
,
        'phone': r'^(\+?\d{1,3}[-.\s]?)?(\(?\d{3}\)?[-.\s]?)?\d{3}[-.\s]?\d{4}'
,
        'credit': r'^(?:\d{4}[-\s]?){3}\d{4}'

    }

    print("=== Data Validation Form ===")

    # Get user inputs
    user_data = {
        'email': input("Enter your email: "),
        'url': input("Enter website URL: "),
        'phone': input("Enter phone number: "),
        'credit': input("Enter credit card number: ")
    }

    # Validate and display results
    print("\n=== Validation Results ===")
    for field, value in user_data.items():
        if re.match(patterns[field], value):
            print(f"{field.title()}: Valid")
        else:
            print(f"{field.title()}: Invalid")

# Main program loop
def main():
    while True:
        validate_data()

        #Asking if the user wants to continue
        retry = input("\nWant to validate again? (y/n): ").lower()
        if retry != 'y':
            print("Thanks for using the validator!")
            break
        print()

if __name__ == "__main__":
    main()

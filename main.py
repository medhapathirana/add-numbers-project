from inputs import get_numbers
from calculator import add_numbers

while True:
    try:
        num1, num2 = get_numbers()
        add_numbers(num1, num2)
    except ValueError:
        print("Please enter valid integers.")
        continue

    choice = input("Do you want to add more numbers? (yes/no): ").strip().lower()
    if choice != "yes":
        print("Goodbye!")
        break

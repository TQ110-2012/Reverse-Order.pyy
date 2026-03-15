# Get user input
number = input("Please enter a number: ")

# Initialize digit count
digit_count = 0

# Check if the input is a valid integer
if number.isdigit():
    # Use a while loop to count digits
    while len(number) > 0:
        digit_count += 1
        number = number[1:]  # Remove the first character

    print("Total digits:", digit_count)
else:
    print("Please enter a valid integer.")
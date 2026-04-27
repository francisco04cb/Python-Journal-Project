# Python Journal Project
# Francisco Cardenas 04/26/2026
# Movie Ticket Price Calculator
# This program asks the user for their age and tells them
# how much a movie ticket would cost.

# This function receives the user age and determines the ticket type and price.
def calculate_ticket_price(age):
    # If the user is 12 years old or younger, that means that they get a
    # child ticket.
    if age <= 12:
        ticket_type = "Child Ticket"
        price = 8

    # If the user is 65 years old or older, they would get a senior ticket.
    elif age >= 65:
        ticket_type = "Senior Ticket"
        price = 9

    # Otherwise, the user would get a regular adult ticket.
    else:
        ticket_type = "Adult Ticket"
        price = 12

    # This returns both the ticket type and price to the main program.
    return ticket_type, price


# Ask the user to enter their age.
# The int() function converts the input from a string into a number.
age = int(input("Enter your age: "))

# Call the function and store the results.
ticket_type, price = calculate_ticket_price(age)

# Display the final result to the user.
print("Ticket Type:", ticket_type)
print("Ticket Price: $" + str(price))
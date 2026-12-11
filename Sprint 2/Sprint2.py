# Program Name: Sprint2.py
# Course: IT3883/Section 01
# Student Name: Jack Rivers
# Assignment Number: Final Exam
# Due Date: 12/10/2026
# Purpose: The user enters a coin amount in a sentence, then the program changes it into a proper amount using decimals.
# The version has had multiple bugs fixed from the previous version.
# No specific resources used, other than Python functions.

# import libraries
from decimal import Decimal

def calculate_coins(sentence):

    # define coins using decimal
    coins = {
        "penny": Decimal("0.01"),
        "pennies": Decimal("0.01"),
        "nickel": Decimal("0.05"),
        "nickels": Decimal("0.05"),
        "dime": Decimal("0.10"),
        "dimes": Decimal("0.10"),
        "quarter": Decimal("0.25"),
        "quarters": Decimal("0.25")
    }

    total = Decimal("0.00")

    # separate coin amount
    amounts = sentence.lower().split(" and ")

    for amount in amounts:
        parts = amount.split()

        if len(parts) != 2:
            raise ValueError("Invalid description.")

        # define variables
        quantity = int(parts[0])
        coin = parts[1]

        # define errors
        if quantity < 0:
            raise ValueError("Quantity can't be negative.")

        if coin not in coins:
            raise ValueError("Invalid coin type.")

        # calculate coin value
        total += quantity * coins[coin]

    return total

try:
    sentence = input("Enter coin amounts: ")

    # calculate/display total
    total = calculate_coins(sentence)

    # print total to two decimals
    print(f"Total amount: ${total:.2f}")

except ValueError as error:
    print("Error:", error)
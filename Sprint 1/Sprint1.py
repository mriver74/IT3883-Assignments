# Program Name: Sprint1.py
# Course: IT3883/Section 01
# Student Name: Jack Rivers
# Assignment Number: Final Exam
# Due Date: 12/10/2026
# Purpose: The user enters a coin amount in a sentence, then the program changes it into a proper amount using decimals.
# No specific resources used, other than Python functions.

def calculate_coins(sentence):

    # define coins
    coins = {
        "penny": 0.01,
        "pennies": 0.01,
        "nickel": 0.05,
        "nickels": 0.05,
        "dime": 0.10,
        "dimes": 0.10,
        "quarter": 0.25,
        "quarters": 0.25
    }

    total = 0

    # separate coin amount
    amounts = sentence.lower().split(" and ")

    for amount in amounts:
        quantity, coin = amount.split()

        # calculate coin value
        total += int(quantity) * coins[coin]

    return total

# prompt user input
sentence = input("Enter coin amounts: ")

# calculate/display total
total = calculate_coins(sentence)

# print total to two decimals
print(f"Total amount: ${total:.2f}")

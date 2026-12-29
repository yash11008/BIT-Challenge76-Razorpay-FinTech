"""BIT Challenge 76 – Week 1, Day 4
Five beginner conditional/loop exercises using fictional fintech examples.

All data is sample data. This program does not connect to a bank or payment gateway.
Run: python day4_fintech_logic_exercises.py
"""

from decimal import Decimal


def exercise_1_amount_check() -> None:
    """Use if/elif/else to classify a sample amount."""
    print("\nExercise 1 – Amount validation")
    amount = Decimal("250.00")
    if amount < 0:
        result = "Invalid: amount cannot be negative."
    elif amount == 0:
        result = "Amount is zero."
    else:
        result = "Amount is positive."
    print(f"Sample amount ₹{amount:.2f}: {result}")


def exercise_2_daily_limit() -> None:
    """Use a condition to check a fictional daily spending limit."""
    print("\nExercise 2 – Daily limit check")
    daily_limit = Decimal("5000.00")
    requested_amount = Decimal("1200.00")
    if requested_amount <= daily_limit:
        print(f"₹{requested_amount:.2f} is within the sample limit of ₹{daily_limit:.2f}.")
    else:
        print("The sample amount is above the limit.")


def exercise_3_transaction_total() -> None:
    """Use a for loop to add fictional transaction amounts."""
    print("\nExercise 3 – Add sample transactions")
    transactions = [Decimal("120.00"), Decimal("250.50"), Decimal("99.50")]
    total = Decimal("0.00")
    for amount in transactions:
        total += amount
        print(f"Added ₹{amount:.2f}; running total = ₹{total:.2f}")
    print(f"Final sample total: ₹{total:.2f}")


def exercise_4_count_statuses() -> None:
    """Use a loop and conditions to count sample transaction statuses."""
    print("\nExercise 4 – Count transaction statuses")
    statuses = ["SUCCESS", "FAILED", "SUCCESS", "PENDING", "FAILED"]
    counts = {"SUCCESS": 0, "FAILED": 0, "PENDING": 0}
    for status in statuses:
        if status in counts:
            counts[status] += 1
    for status, count in counts.items():
        print(f"{status}: {count}")


def exercise_5_find_large_transactions() -> None:
    """Use a loop and condition to identify amounts above a threshold."""
    print("\nExercise 5 – Find larger sample transactions")
    transactions = [Decimal("450.00"), Decimal("1500.00"), Decimal("800.00"), Decimal("2200.00")]
    threshold = Decimal("1000.00")
    matches = 0
    for index, amount in enumerate(transactions, start=1):
        if amount > threshold:
            print(f"Transaction {index}: ₹{amount:.2f} is above ₹{threshold:.2f}.")
            matches += 1
    print(f"Number of sample transactions above threshold: {matches}")


def main() -> None:
    print("BIT Challenge 76 – Five FinTech Logic Exercises")
    print("All examples use fictional data and are for practice only.")
    exercise_1_amount_check()
    exercise_2_daily_limit()
    exercise_3_transaction_total()
    exercise_4_count_statuses()
    exercise_5_find_large_transactions()
    print("\nCompleted all five practice exercises.")
    print("Run the file yourself and capture your actual output as evidence.")


if __name__ == "__main__":
    main()

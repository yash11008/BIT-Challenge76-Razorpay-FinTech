"""BIT Challenge 76 – Week 1, Day 1
Beginner baseline practice for programming and logical thinking.

This is a learning exercise only. It does not connect to Razorpay or process payments.
Run: python day1_baseline_assessment.py
"""


def ask_number(prompt: str) -> float:
    """Read a number and keep asking until the input is valid."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def main() -> None:
    print("BIT Challenge 76 – Day 1 Baseline Assessment")
    print("Topic: Python basics and logical thinking")
    print("This practice does not process real payments.\n")

    # Task 1: variables and data types
    student_name = input("Enter your name: ").strip() or "Student"
    challenge_number = 76
    topics = ["variables", "conditions", "loops"]
    print("\n1) Variables and data types")
    print(f"Hello, {student_name}!")
    print(f"Challenge number: {challenge_number} ({type(challenge_number).__name__})")
    print(f"Topics: {topics} ({type(topics).__name__})")

    # Task 2: arithmetic
    print("\n2) Arithmetic")
    amount = ask_number("Enter a sample order amount (₹): ")
    quantity = ask_number("Enter item quantity: ")
    print(f"Sample total: ₹{amount * quantity:.2f}")

    # Task 3: conditional logic
    print("\n3) Conditional statement")
    if amount > 0 and quantity > 0:
        print("The sample order values are positive.")
    else:
        print("The sample order needs review: amount and quantity must be above zero.")

    # Task 4: loop
    print("\n4) Loop")
    print("Counting three practice steps:")
    for step in range(1, 4):
        print(f"Step {step}")

    # Reflection for the student's own learning log
    print("\n5) Baseline reflection")
    confidence = input("Rate your Python confidence from 1 (new) to 5 (strong): ").strip()
    difficult_topic = input("Which topic needs the most practice? ").strip() or "Not recorded"
    print("\nBaseline summary")
    print(f"Student: {student_name}")
    print(f"Self-rated confidence: {confidence}/5")
    print(f"Topic to practise: {difficult_topic}")
    print("Record your actual result and reflections in your Week 1 learning log.")


if __name__ == "__main__":
    main()

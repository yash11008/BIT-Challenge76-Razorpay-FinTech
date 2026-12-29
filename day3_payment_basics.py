"""BIT Challenge 76 – Week 1, Day 3
Practise variables, data types, input/output and arithmetic with a mock checkout.

This is a local educational simulation only. It does not connect to Razorpay,
create an order, collect payment credentials, or move money.
Run: python day3_payment_basics.py
"""

from decimal import Decimal, InvalidOperation


def read_money(prompt: str) -> Decimal:
    """Read a non-negative amount with two decimal places."""
    while True:
        raw_value = input(prompt).strip()
        try:
            value = Decimal(raw_value)
            if not value.is_finite() or value < 0:
                print("Enter a valid non-negative amount.")
                continue
            return value.quantize(Decimal("0.01"))
        except InvalidOperation:
            print("Enter an amount such as 249.50.")


def read_quantity(prompt: str) -> int:
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Quantity must be at least 1.")
                continue
            return value
        except ValueError:
            print("Enter a whole number, such as 2.")


def main() -> None:
    print("MOCK FINTECH CHECKOUT – LEARNING EXERCISE")
    print("No real payment is made.\n")

    item_name = input("Enter a sample product name: ").strip() or "Sample item"
    unit_price = read_money("Enter unit price (₹): ")
    quantity = read_quantity("Enter quantity: ")

    subtotal = (unit_price * quantity).quantize(Decimal("0.01"))
    # A simple illustrative tax rate for arithmetic practice, not tax advice.
    illustrative_tax_rate = Decimal("0.05")
    tax = (subtotal * illustrative_tax_rate).quantize(Decimal("0.01"))
    total = subtotal + tax

    print("\n--- MOCK ORDER SUMMARY ---")
    print(f"Product: {item_name}")
    print(f"Unit price: ₹{unit_price:.2f}")
    print(f"Quantity: {quantity}")
    print(f"Subtotal: ₹{subtotal:.2f}")
    print(f"Illustrative tax (5%): ₹{tax:.2f}")
    print(f"Mock total: ₹{total:.2f}")
    print("Status: SIMULATION ONLY – NOT A REAL PAYMENT")


if __name__ == "__main__":
    main()

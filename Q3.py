# Online Shopping Discount Eligibility

# Accept input
order_amount = float(input("Enter the order amount (₹): "))
# strip() removes extra spaces, lower() ignores uppercase/lowercase
membership = input("Are you a member? (yes/no): ").strip().lower()

# Boolean expression: the amount is valid only if it is from 0 to 1,00,000
is_valid_amount = (order_amount >= 0) and (order_amount <= 100000)

if not is_valid_amount:
    print("Status: Invalid order amount. It must be between ₹0 and ₹1,00,000.")
else:
    # Decide the discount percentage
    if order_amount >= 5000:
        discount_percent = 15
        eligibility = "Eligible for 15% discount"
    elif membership == "yes" and order_amount >= 2000:
        # Here the amount is already below 5000, because of the first check
        discount_percent = 10
        eligibility = "Eligible for 10% member discount"
    else:
        discount_percent = 0
        eligibility = "Not eligible for any discount"

    # Calculate the amounts
    discount_amount = order_amount * discount_percent / 100
    final_amount = order_amount - discount_amount

    # Display the result
    print("Original amount : ₹", order_amount)
    print("Discount amount : ₹", discount_amount)
    print("Final payable   : ₹", final_amount)
    print("Eligibility     :", eligibility)

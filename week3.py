# Function to calculate final price after applying discount
def calculate_discount(price, discount_percent):
    """
    Calculates the final price after applying a discount.
    If the discount is less than 20%, the original price is returned.
    """
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        final_price = price - discount_amount
        return final_price
    else:
        return price

# Prompt the user to enter original price and discount percentage
original_price = float(input("Enter the original price of the item: "))
discount = float(input("Enter the discount percentage: "))

# Calculate the final price
final_price = calculate_discount(original_price, discount)

# Display the result
if discount >= 20:
    print(f"Final price after {discount}% discount is: {final_price}")
else:
    print(f"No discount applied. The price remains: {final_price}")
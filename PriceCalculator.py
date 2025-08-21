def calculate_discount(price, discount_percent):
    #Function to calculate the final price after applying a discount greater than or equal to 20%
    if discount_percent >= 20:
        final_price = price - (price*(discount_percent / 100))
        return final_price
    else:
        return price
    
    # Prompt the user for input
try:
    price = float(input("Enter the original price of the item: "))
    discount_percent = float(input("Enter the discount percentage: "))

    # Calculate final price
    final_price = calculate_discount(price, discount_percent)

    if final_price < price:
        print(f"Final price after {discount_percent}% discount: {final_price:.2f}")
    else:
        print(f"No discount applied. Final price: {final_price:.2f}")

except ValueError:
    print("Invalid input! Please enter valid numeric values")

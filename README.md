# Price Calculator

## 📌 Overview

The **Price Calculator** is a simple Python script that calculates the
final price of an item after applying a discount.\
- If the discount percentage is **20% or higher**, the discount is
applied.\
- Otherwise, the original price is returned without any discount.

This script is useful for quick calculations of discounted prices in
retail or e-commerce scenarios.

------------------------------------------------------------------------

## ⚙️ Features

-   Accepts user input for **original price** and **discount
    percentage**.\
-   Automatically applies discount **only if it is 20% or higher**.\
-   Handles invalid inputs (non-numeric values).\
-   Displays the final price clearly to the user.

------------------------------------------------------------------------

## 🚀 How to Use

1.  Make sure you have **Python 3.x** installed.\
2.  Download or clone this repository.\
3.  Run the script in your terminal or command prompt:

``` bash
python PriceCalculator.py
```

4.  Enter the required inputs when prompted:
    -   Original price of the item\
    -   Discount percentage

------------------------------------------------------------------------

## 💻 Example Run

``` text
Enter the original price of the item: 100
Enter the discount percentage: 25
Final price after 25% discount: 75.00
```

If the discount is less than 20%:

``` text
Enter the original price of the item: 100
Enter the discount percentage: 10
No discount applied. Final price: 100.00
```

------------------------------------------------------------------------

## 📂 File Structure

-   `PriceCalculator.py` → Main script containing the function and user
    interaction.

------------------------------------------------------------------------

## 🛠️ Function Definition

``` python
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        final_price = price - (price * (discount_percent / 100))
        return final_price
    else:
        return price
```

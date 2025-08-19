def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount if it's 20% or higher.
    
    Args:
        price (float): The original price of the item
        discount_percent (float): The discount percentage
    
    Returns:
        float: The final price after discount (if applicable) or original price
    """
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

def main():
    """Main function to handle user input and display results."""
    try:
        # Get user input
        original_price = float(input("Enter the original price of the item: $"))
        discount_percentage = float(input("Enter the discount percentage: "))
        
        # Validate inputs
        if original_price < 0:
            print("Error: Price cannot be negative.")
            return
        
        if discount_percentage < 0:
            print("Error: Discount percentage cannot be negative.")
            return
        
        # Calculate the final price
        final_price = calculate_discount(original_price, discount_percentage)
        
        # Display the result
        if discount_percentage >= 20:
            savings = original_price - final_price
            print(f"\nDiscount applied: {discount_percentage}%")
            print(f"Original price: ${original_price:.2f}")
            print(f"You saved: ${savings:.2f}")
            print(f"Final price: ${final_price:.2f}")
        else:
            print(f"\nNo discount applied (minimum 20% required)")
            print(f"Final price: ${final_price:.2f}")
    
    except ValueError:
        print("Error: Please enter valid numbers for price and discount percentage.")
    except KeyboardInterrupt:
        print("\nProgram terminated by user.")

if __name__ == "__main__":
    main()
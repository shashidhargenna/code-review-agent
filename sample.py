def calculate_bill(unit_price, quantity):
    """
    Calculate the final bill amount after applying a discount.

    Parameters:
    unit_price (float): The price per unit of the item.
    quantity (int): The number of items purchased.

    Returns:
    float: The final amount after discount.
    """
    total_amount = unit_price * quantity
    discount_amount = total_amount * 0.10
    final_amount = total_amount - discount_amount
    return final_amount


def calculate_tax(amount):
    """
    Calculate the total amount including tax.

    Parameters:
    amount (float): The initial amount before tax.

    Returns:
    float: The total amount after adding tax.
    """
    tax_amount = amount * 0.18
    return amount + tax_amount


if __name__ == "__main__":
    print(calculate_bill(2, 500))
    print(calculate_tax(900))
def calculate_average_order_value(orders):
    if not orders:
        return 0
    valid_amounts = [
        order.get("amount")
        for order in orders
        if order.get("status") != "cancelled"
        and isinstance(order.get("amount"), (int, float))
        and order.get("amount") >= 0
    ]
    
    if not valid_amounts:
        return 0
    
    return sum(valid_amounts) / len(valid_amounts)
from services.calculator import calculate_order_total

def generate_revenue_report(orders: list) -> dict:
    total_revenue = 0.0
    valid_orders_count = 0

    for order in orders:
        if order.get("status") != "completed":
            continue

        try:
            order_sum = calculate_order_total(order)
        except ValueError:
            continue

        total_revenue += order_sum
        valid_orders_count += 1

    return {
        "orders_processed": valid_orders_count,
        "total_revenue": round(total_revenue, 2),
        "average_check": round(
            total_revenue / valid_orders_count, 2
        ) if valid_orders_count else 0.0
    }

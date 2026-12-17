# Модуль расчета стоимости заказа ИС "OrderService"

VAT_RATE = 0.20  # Налоговая ставка

def calculate_order_total(order: dict) -> float:
    items = order.get("items", [])
    subtotal = 0.0

    for item in items:
        if item["price"] < 0:
            raise ValueError("Цена не может быть отрицательной")

        subtotal += item["price"] * item["qty"]

    # Применение скидки
    if subtotal > 5000:
        subtotal *= 0.90

    # Начисление НДС после скидки
    total = subtotal * (1 + VAT_RATE)

    return round(total, 2)

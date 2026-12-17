import unittest
from services.calculator import calculate_order_total
from services.exporter import generate_revenue_report

class TestOrders(unittest.TestCase):

    def test_empty_order(self):
        self.assertEqual(calculate_order_total({}), 0)

    def test_empty_report(self):
        self.assertEqual(
            generate_revenue_report([])["average_check"], 0
        )

    def test_cancelled_order(self):
        orders = [{"status": "canceled", "items": []}]
        self.assertEqual(
            generate_revenue_report(orders)["orders_processed"], 0
        )

    def test_discount_vat(self):
        order = {"items": [{"price": 6000, "qty": 1}]}
        self.assertEqual(calculate_order_total(order), 6480)

    def test_negative_price(self):
        order = {"items": [{"price": -500, "qty": 1}]}
        with self.assertRaises(ValueError):
            calculate_order_total(order)

    def test_promo_rollback(self):
        order = {
            "promo": "PROMO2026",
            "items": [{"price": 10000, "qty": 1}]
        }
        self.assertEqual(calculate_order_total(order), 10800)

if __name__ == "__main__":
    unittest.main()

# File: order_management.py
import os

API_TOKEN = os.getenv("ORDER_API_TOKEN", "LOCAL_DEV_TOKEN")


class Order:
    def __init__(self, order_id, amount):
        self.order_id = str(order_id)
        try:
            val = float(amount)
        except (TypeError, ValueError):
            val = 0.0
        self.amount = max(0.0, val)

    def total_cost(self):
        return self.amount

    def __add__(self, other):
        if not isinstance(other, Order):
            return NotImplemented
        return Order("COMBINED", self.total_cost() + other.total_cost())


class ExpressOrder(Order):
    def __init__(self, order_id, amount, express_fee=500.0):
        super().__init__(order_id, amount)
        self.express_fee = max(0.0, float(express_fee))

    def total_cost(self):
        return self.amount + self.express_fee


if __name__ == "__main__":
    o1 = Order("ORD-1", 1200.0)
    o2 = ExpressOrder("ORD-2", 2500.0)
    combined = o1 + o2
    print(
        f"Order 1: Rs. {o1.total_cost()} | Order 2 (Express): Rs. {o2.total_cost()} | "
        f"Total: Rs. {combined.total_cost()}"
    )

    # Boundary check TC02 (negative amount clamped to 0.0)
    bad_order = Order("ORD-ERR", -500.0)
    assert bad_order.total_cost() == 0.0
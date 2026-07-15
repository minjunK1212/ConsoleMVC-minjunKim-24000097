from model.order_status import OrderStatus


class Order:
    def __init__(self, order_id, sample_id, customer_name, quantity):
        self.order_id = order_id
        self.sample_id = sample_id
        self.customer_name = customer_name
        self.quantity = quantity
        self.status = OrderStatus.RESERVED

    def __repr__(self):
        return (
            f"Order(order_id={self.order_id!r}, sample_id={self.sample_id!r}, "
            f"customer_name={self.customer_name!r}, quantity={self.quantity}, "
            f"status={self.status.value})"
        )

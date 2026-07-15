from model.order_status import OrderStatus


class ShipmentController:
    """CONFIRMED 상태 주문의 출고 처리를 담당하는 컨트롤러."""

    def __init__(self, order_controller):
        self._order_controller = order_controller

    def list_shippable_orders(self):
        return self._order_controller.list_orders_by_status(OrderStatus.CONFIRMED)

    def release_order(self, order_id):
        order = self._order_controller.get_order(order_id)
        if order is None or order.status != OrderStatus.CONFIRMED:
            return None
        # TODO: 출고 일시 기록 등 부가 정보 처리 구현
        order.status = OrderStatus.RELEASED
        return order

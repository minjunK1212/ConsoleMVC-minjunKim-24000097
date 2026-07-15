from model.order_status import OrderStatus


class MonitoringController:
    """상태별 주문 수 및 시료별 재고 현황을 담당하는 컨트롤러."""

    def __init__(self, sample_controller, order_controller):
        self._sample_controller = sample_controller
        self._order_controller = order_controller

    def count_orders_by_status(self):
        counts = {status: 0 for status in OrderStatus if status != OrderStatus.REJECTED}
        for order in self._order_controller.all_orders():
            if order.status in counts:
                counts[order.status] += 1
        return counts

    def stock_status(self):
        """
        TODO: 시료별 주문 대비 재고 상태(여유/부족/고갈) 산출 로직 구현
        """
        return list(self._sample_controller.list_samples())

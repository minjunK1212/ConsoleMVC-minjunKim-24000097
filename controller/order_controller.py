from model.order import Order
from model.order_status import OrderStatus
from model.production_line import ProductionJob


class OrderController:
    """주문 접수 / 승인 / 거절을 담당하는 컨트롤러."""

    def __init__(self, sample_controller, production_controller):
        self._orders = {}
        self._next_order_seq = 1
        self._sample_controller = sample_controller
        self._production_controller = production_controller

    def reserve_order(self, sample_id, customer_name, quantity):
        # TODO: 존재하지 않는 sample_id 처리, 수량 유효성 검사 구현
        order_id = f"ORD-{self._next_order_seq:04d}"
        self._next_order_seq += 1
        order = Order(order_id, sample_id, customer_name, quantity)
        self._orders[order_id] = order
        return order

    def list_orders_by_status(self, status: OrderStatus):
        return [o for o in self._orders.values() if o.status == status]

    def approve_order(self, order_id):
        """
        TODO: 실제 승인 로직 구현
        - 재고 충분 -> CONFIRMED 전환
        - 재고 부족 -> ProductionLine 큐 등록 후 PRODUCING 전환
          (실 생산량 = ceil(부족분 / 수율), 총 생산 시간 = 평균 생산시간 * 실 생산량)
        """
        order = self._orders.get(order_id)
        if order is None:
            return None

        sample = self._sample_controller.get_sample(order.sample_id)
        if sample is not None and sample.stock_quantity >= order.quantity:
            order.status = OrderStatus.CONFIRMED
        else:
            job = ProductionJob(
                order_id=order.order_id,
                sample_id=order.sample_id,
                shortage_quantity=0,  # TODO: 실제 부족분 계산
                actual_quantity=0,  # TODO: 실 생산량 계산
                total_process_time=0,  # TODO: 총 생산 시간 계산
            )
            self._production_controller.enqueue_job(job)
            order.status = OrderStatus.PRODUCING
        return order

    def reject_order(self, order_id):
        order = self._orders.get(order_id)
        if order is None:
            return None
        order.status = OrderStatus.REJECTED
        return order

    def get_order(self, order_id):
        return self._orders.get(order_id)

    def all_orders(self):
        return list(self._orders.values())

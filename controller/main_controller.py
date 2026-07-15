from controller.sample_controller import SampleController
from controller.order_controller import OrderController
from controller.production_controller import ProductionController
from controller.monitoring_controller import MonitoringController
from controller.shipment_controller import ShipmentController

from view.main_menu_view import MainMenuView
from view.sample_view import SampleView
from view.order_view import OrderView
from view.monitoring_view import MonitoringView
from view.production_view import ProductionView
from view.shipment_view import ShipmentView


class MainController:
    """메인 메뉴 라우팅을 담당하는 최상위 컨트롤러."""

    def __init__(self):
        self.sample_controller = SampleController()
        self.production_controller = ProductionController()
        self.order_controller = OrderController(self.sample_controller, self.production_controller)
        self.monitoring_controller = MonitoringController(self.sample_controller, self.order_controller)
        self.shipment_controller = ShipmentController(self.order_controller)

        self.main_menu_view = MainMenuView()
        self.sample_view = SampleView()
        self.order_view = OrderView()
        self.monitoring_view = MonitoringView()
        self.production_view = ProductionView()
        self.shipment_view = ShipmentView()

    def run(self):
        while True:
            self.main_menu_view.show_menu()
            choice = self.main_menu_view.read_choice()
            if choice == "1":
                self._run_sample_menu()
            elif choice == "2":
                self._run_order_menu()
            elif choice == "3":
                self._run_approval_menu()
            elif choice == "4":
                self._run_monitoring_menu()
            elif choice == "5":
                self._run_production_menu()
            elif choice == "6":
                self._run_shipment_menu()
            elif choice == "0":
                self.main_menu_view.show_message("시스템을 종료합니다.")
                break
            else:
                self.main_menu_view.show_message("올바르지 않은 선택입니다.")

    def _run_sample_menu(self):
        while True:
            self.sample_view.show_submenu()
            choice = self.sample_view.read_choice()
            if choice == "1":
                sample_id, name, avg_process_time, yield_rate = self.sample_view.read_new_sample()
                sample = self.sample_controller.register_sample(sample_id, name, avg_process_time, yield_rate)
                self.sample_view.show_message(f"등록 완료: {sample}")
            elif choice == "2":
                self.sample_view.show_samples(self.sample_controller.list_samples())
            elif choice == "3":
                keyword = self.sample_view.read_keyword()
                self.sample_view.show_samples(self.sample_controller.search_samples(keyword))
            elif choice == "0":
                break
            else:
                self.sample_view.show_message("올바르지 않은 선택입니다.")

    def _run_order_menu(self):
        while True:
            self.order_view.show_submenu()
            choice = self.order_view.read_choice()
            if choice == "1":
                sample_id, customer_name, quantity = self.order_view.read_new_order()
                order = self.order_controller.reserve_order(sample_id, customer_name, quantity)
                self.order_view.show_message("예약 접수 완료.")
                self.order_view.show_order(order)
            elif choice == "0":
                break
            else:
                self.order_view.show_message("올바르지 않은 선택입니다.")

    def _run_approval_menu(self):
        from model.order_status import OrderStatus

        while True:
            self.order_view.show_submenu()
            reserved_orders = self.order_controller.list_orders_by_status(OrderStatus.RESERVED)
            self.order_view.show_orders(reserved_orders)
            order_id = self.order_view.read_order_id()
            if order_id == "0":
                break
            decision = self.order_view.read_approve_or_reject()
            if decision == "Y":
                order = self.order_controller.approve_order(order_id)
            elif decision == "N":
                order = self.order_controller.reject_order(order_id)
            else:
                self.order_view.show_message("올바르지 않은 선택입니다.")
                continue
            self.order_view.show_order(order)

    def _run_monitoring_menu(self):
        while True:
            self.monitoring_view.show_submenu()
            choice = self.monitoring_view.read_choice()
            if choice == "1":
                self.monitoring_view.show_order_counts(self.monitoring_controller.count_orders_by_status())
            elif choice == "2":
                self.monitoring_view.show_stock(self.monitoring_controller.stock_status())
            elif choice == "0":
                break
            else:
                self.main_menu_view.show_message("올바르지 않은 선택입니다.")

    def _run_production_menu(self):
        self.production_view.show_current_job(self.production_controller.get_current_job())
        self.production_view.show_queue(self.production_controller.get_queue())

    def _run_shipment_menu(self):
        orders = self.shipment_controller.list_shippable_orders()
        self.shipment_view.show_shippable_orders(orders)
        if not orders:
            return
        order_id = self.shipment_view.read_order_id()
        order = self.shipment_controller.release_order(order_id)
        if order is None:
            self.shipment_view.show_message("출고 처리에 실패했습니다.")
        else:
            self.shipment_view.show_message("출고 처리 완료.")
            self.order_view.show_order(order)

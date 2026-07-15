class OrderView:
    def show_submenu(self):
        print("-" * 60)
        print("[1] 주문 접수  [2] 접수 목록/승인/거절  [0] 뒤로")

    def read_choice(self):
        return input("선택 > ").strip()

    def read_new_order(self):
        sample_id = input("시료 ID > ").strip()
        customer_name = input("고객명 > ").strip()
        quantity = int(input("주문 수량 > ").strip())
        return sample_id, customer_name, quantity

    def show_order(self, order):
        print(order)

    def show_orders(self, orders):
        if not orders:
            print("접수 대기 중인 주문이 없습니다.")
            return
        print(f"{'주문번호':<12}{'고객명':<16}{'시료ID':<10}{'수량':<8}{'상태':<12}")
        for o in orders:
            print(f"{o.order_id:<12}{o.customer_name:<16}{o.sample_id:<10}{o.quantity:<8}{o.status.value:<12}")

    def read_order_id(self):
        return input("주문번호 > ").strip()

    def read_approve_or_reject(self):
        return input("[Y] 승인  [N] 거절 > ").strip().upper()

    def show_message(self, message):
        print(message)

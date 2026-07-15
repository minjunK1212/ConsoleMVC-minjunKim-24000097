class MonitoringView:
    def show_submenu(self):
        print("-" * 60)
        print("[1] 주문량 확인  [2] 재고량 확인  [0] 뒤로")

    def read_choice(self):
        return input("선택 > ").strip()

    def show_order_counts(self, counts):
        print("상태별 주문 현황")
        for status, count in counts.items():
            print(f"  {status.value:<12}{count}건")

    def show_stock(self, samples):
        if not samples:
            print("등록된 시료가 없습니다.")
            return
        print(f"{'시료명':<20}{'재고':<8}")
        for s in samples:
            print(f"{s.name:<20}{s.stock_quantity:<8}")

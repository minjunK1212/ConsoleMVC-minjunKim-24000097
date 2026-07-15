class ProductionView:
    def show_current_job(self, job):
        print("-" * 60)
        print("현재 처리 중인 작업")
        print(job if job else "  진행 중인 작업이 없습니다.")

    def show_queue(self, queue):
        print("대기 중인 작업 (FIFO)")
        if not queue:
            print("  대기 중인 작업이 없습니다.")
            return
        for idx, job in enumerate(queue, start=1):
            print(f"  {idx}. {job}")

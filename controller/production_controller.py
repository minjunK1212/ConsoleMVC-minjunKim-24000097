from model.production_line import ProductionLine


class ProductionController:
    """생산 라인(큐, 현재 작업)을 담당하는 컨트롤러."""

    def __init__(self):
        self._line = ProductionLine()

    def enqueue_job(self, job):
        self._line.enqueue(job)
        if self._line.current_job is None:
            self._advance()

    def _advance(self):
        # TODO: FIFO 스케줄링에 따라 다음 작업을 current_job으로 이동, 생산 진행률/완료 처리 구현
        self._line.current_job = self._line.dequeue()

    def get_current_job(self):
        return self._line.current_job

    def get_queue(self):
        return list(self._line.queue)

    def complete_current_job(self):
        # TODO: 생산 완료 시 재고 반영 및 주문 상태 PRODUCING -> CONFIRMED 전환 구현
        self._advance()

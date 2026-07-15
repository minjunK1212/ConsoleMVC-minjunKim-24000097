from collections import deque


class ProductionJob:
    def __init__(self, order_id, sample_id, shortage_quantity, actual_quantity, total_process_time):
        self.order_id = order_id
        self.sample_id = sample_id
        self.shortage_quantity = shortage_quantity
        self.actual_quantity = actual_quantity
        self.total_process_time = total_process_time

    def __repr__(self):
        return (
            f"ProductionJob(order_id={self.order_id!r}, sample_id={self.sample_id!r}, "
            f"shortage_quantity={self.shortage_quantity}, actual_quantity={self.actual_quantity}, "
            f"total_process_time={self.total_process_time})"
        )


class ProductionLine:
    def __init__(self):
        self.queue = deque()
        self.current_job = None

    def enqueue(self, job):
        self.queue.append(job)

    def dequeue(self):
        return self.queue.popleft() if self.queue else None

    def __repr__(self):
        return f"ProductionLine(current_job={self.current_job!r}, queued={len(self.queue)})"

class Sample:
    def __init__(self, sample_id, name, avg_process_time, yield_rate, stock_quantity=0):
        self.sample_id = sample_id
        self.name = name
        self.avg_process_time = avg_process_time
        self.yield_rate = yield_rate
        self.stock_quantity = stock_quantity

    def __repr__(self):
        return (
            f"Sample(sample_id={self.sample_id!r}, name={self.name!r}, "
            f"avg_process_time={self.avg_process_time}, yield_rate={self.yield_rate}, "
            f"stock_quantity={self.stock_quantity})"
        )

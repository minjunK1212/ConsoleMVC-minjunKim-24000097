from model.sample import Sample


class SampleController:
    """시료 등록 / 조회 / 검색을 담당하는 컨트롤러."""

    def __init__(self):
        self._samples = {}

    def register_sample(self, sample_id, name, avg_process_time, yield_rate):
        # TODO: 중복 ID 검증, 입력값 유효성 검사(수율 0~1 범위 등) 구현
        sample = Sample(sample_id, name, avg_process_time, yield_rate)
        self._samples[sample_id] = sample
        return sample

    def list_samples(self):
        return list(self._samples.values())

    def search_samples(self, keyword):
        # TODO: 이름 외 다른 속성(ID 등) 기준 검색 옵션 추가
        return [s for s in self._samples.values() if keyword.lower() in s.name.lower()]

    def get_sample(self, sample_id):
        return self._samples.get(sample_id)

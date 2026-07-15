# ConsoleMVC

반도체 시료 생산주문관리 시스템 — MVC 스켈레톤 코드 (PoC)

## 실행 방법

```bash
py main.py
```

Windows 콘솔에서 한글이 깨져 보이면 코드페이지 문제이므로 아래처럼 실행하세요.

```bash
set PYTHONIOENCODING=utf-8
py main.py
```

## 패키지 구조

```
ConsoleMVC/
├── main.py                 # 엔트리포인트
├── model/                  # 도메인 데이터 (상태/필드만 보유, 로직 없음)
│   ├── order_status.py     # 주문 상태 Enum (RESERVED/REJECTED/PRODUCING/CONFIRMED/RELEASED)
│   ├── sample.py            # 시료
│   ├── order.py             # 주문
│   └── production_line.py   # 생산 라인, 생산 작업(Job), FIFO 큐
├── controller/              # 메뉴별 비즈니스 로직 (Model만 조작, 입출력 없음)
│   ├── sample_controller.py
│   ├── order_controller.py
│   ├── production_controller.py
│   ├── monitoring_controller.py
│   ├── shipment_controller.py
│   └── main_controller.py   # 메인 메뉴 라우팅 + 각 View/Controller 조립
└── view/                    # 콘솔 입출력 전담 (비즈니스 로직 없음)
    ├── main_menu_view.py
    ├── sample_view.py
    ├── order_view.py
    ├── monitoring_view.py
    ├── production_view.py
    └── shipment_view.py
```

## 역할 분리 원칙

- **Model**: 시료/주문/생산라인 데이터와 상태만 표현. 비즈니스 규칙을 갖지 않음.
- **Controller**: 각 기능(시료/주문/모니터링/생산/출고)의 처리 흐름을 담당. 콘솔 입출력에 의존하지 않아 단위 테스트가 용이함.
- **View**: 화면 표시와 사용자 입력만 담당. 어떤 비즈니스 판단도 하지 않음.
- **MainController**: 나머지 컨트롤러와 뷰를 조립하고, 메인 메뉴 선택에 따라 각 서브 메뉴 루프를 실행.

## 현재 범위 (구조 PoC)

이번 PoC는 **패키지 구조와 역할 분리**를 검증하는 것이 목적이므로, 아래 항목은 의도적으로 `TODO`로 남겨두었습니다.

- 재고 충분/부족 판정에 따른 실 생산량(`ceil(부족분 / 수율)`), 총 생산 시간 계산
- 생산 큐의 실제 진행률/완료 처리 및 완료 시 재고 반영
- 시료별 재고 상태(여유/부족/고갈) 판정
- 데이터 영속성(파일/DB 저장) — 별도 PoC(`DataPersistence`)에서 다룸

## 실행 흐름 확인

`py main.py` 실행 후 시료 등록 → 조회 → 주문 접수 → 승인/거절 → 모니터링 → 생산라인 조회 → 출고 처리까지 전체 메뉴를 오류 없이 순회하는 것을 확인했습니다.

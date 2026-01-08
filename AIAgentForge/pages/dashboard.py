"""
여기서의 역할은
state 모듈에서 DashboardState를 가져와서, 그 안에 담긴 데이터를 사용자에게 시각적으로 표현하는 것.

핵심 원칙 -> UI = f(State), UI는 상태에 대한 함수
"""
import reflex as rx
from AIAgentForge.state.dashboard_state import DashboardState

def dashboard_page() -> rx.Component:
    """
    대시보드의 메인 페이지 UI를 정의하는 컴포넌트 함수.
    """
    return rx.vstack(
        rx.heading("사용자 대시보드", size="8"),
        rx.table.root(
            rx.table.header(
                rx.table.row(
                    rx.table.column_header_cell("이름"),
                    rx.table.column_header_cell("나이"),
                    rx.table.column_header_cell("역할"),
                )
            ),
            # 테이블 본문을 추가하고 상태와 연결
            rx.table.body(
                # UI 컴포넌트가 서버에 존재하는 변수 직접 참조
                rx.foreach(
                    DashboardState.users,
                    lambda user: rx.table.row(
                        rx.table.cell(user["name"]),
                        rx.table.cell(user["age"]),
                        rx.table.cell(user["role"]),
                    ),
                )
            ),
        ),
        rx.divider(),
        rx.hstack(
            rx.input(placeholder="이름", name="name"),
            rx.input(placeholder="나이", name="age", type="number"),
            rx.button("사용자 추가"),
            justify="center",
        ),
        spacing="5",
        align="center",
        padding_y="2em",
    )
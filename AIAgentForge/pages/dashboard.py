"""
여기서의 역할은
state 모듈에서 DashboardState를 가져와서, 그 안에 담긴 데이터를 사용자에게 시각적으로 표현하는 것.

핵심 원칙 -> UI = f(State), UI는 상태에 대한 함수
"""
import reflex as rx
import reflex_chakra as rc
from AIAgentForge.state.dashboard_state import DashboardState

def dashboard_page() -> rx.Component:
    """
    대시보드의 메인 페이지 UI를 정의하는 컴포넌트 함수.
    """
    return rx.vstack(
        rx.heading("사용자 대시보드", size="8"),
        # 총 사용자 수를 표시하는 스탯 컴포넌트 추가
        rc.stat(
            rc.stat_label("총 사용지"),
            rc.stat_number(f"{DashboardState.total_users} 명"),
        ),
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
        # 막대 차트 추가
        rx.recharts.bar_chart(
            rx.recharts.bar(
                data_key="age", stroke="#8884d8", fill="#8884d8"
            ),
            rx.recharts.x_axis(data_key="name"),
            rx.recharts.y_axis(),
            data=DashboardState.users, # 테이블과 동일한 상태 사용.
            height=300,
            width="100%",
        ),

        # 폼 컴포넌트로 상호작용 부분을 감싸고 이벤트 핸들러 연결.
        rx.form(
            rx.hstack(
                rx.input(placeholder="이름", name="name", required=True),
                rx.input(placeholder="나이", name="age", type="number", required=True),
                rx.button("사용자 추가", type="submit"),
                justify="center",
            ),
            # 폼이 제출될 때, ~메서드를 호출하도록 Reflex에 지시.
            on_submit=DashboardState.add_user,
            # 제출 후 입력 필드를 자동으로 비워줌.
            reset_on_submit=True,
        ),
        spacing="5",
        align="center",
        padding_y="2em",
    )
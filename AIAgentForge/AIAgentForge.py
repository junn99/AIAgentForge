"""
애플리케이션 조립
1. State 정의
2. UI 모듈 정의
를 다 했으면

이 조각들을 하나로 묶어서 애플리케이션으로 만드는 지휘자 역할을 하는 파일.
"""
import reflex as rx
from AIAgentForge.pages.dashboard import dashboard_page

# 애플리케이션 인스턴스 정의
# 테마, 스타일 등 앱 전반의 설정을 위한 설정 객체 생성
app = rx.App()

# 패이지 컴포넌트를 URL 경로에 추가(라우팅)
# 루트 URL("/")에 dashboard_page 연결
app.add_page(dashboard_page, route="/")
# 문서 내의 모든 상대적인 URL이 참조할 **기준 URL(Base URL)**을 정의합니다.
# dcc (dash_core_components)는 사용하지 않으므로 제거합니다.
from dash import Dash, html

# 앱이 배포될 때 사용할 Base URL (상대 경로 기준이 되는 경로)
# 로컬에서 그냥 테스트할 때는 이 값이 꼭 필요하진 않지만,
# 예시를 위해 그대로 둡니다.
base_url_path = "/my-dash-app/"

# Dash가 사용하는 HTML 기본 템플릿(index.html 역할)
CUSTOM_INDEX_STRING = f"""
<!DOCTYPE html>
<html>
    <head>
        {{%metas%}}  <!-- Dash가 자동으로 넣는 meta 태그들 -->
        <meta charset="UTF-8">
        <title>Dash Base Component Example</title>
        {{%favicon%}}  <!-- /assets/favicon.ico 가 있으면 자동 사용 -->
        {{%css%}}      <!-- /assets/*.css 및 컴포넌트 CSS 로딩 -->
        <base href="{base_url_path}" target="_blank">
    </head>
    <body>
        {{%app_entry%}}   <!-- Dash 앱이 실제로 렌더링되는 위치 -->
        <footer>
            {{%config%}}   <!-- 프론트엔드 설정(JSON) -->
            {{%scripts%}}  <!-- Dash가 필요로 하는 JS 번들 -->
            {{%renderer%}} <!-- new DashRenderer(...) 가 들어감 -->
        </footer>
    </body>
</html>
"""

# Dash 애플리케이션 초기화 (커스텀 index_string 사용)
app = Dash(__name__, index_string=CUSTOM_INDEX_STRING)

# 레이아웃 정의
app.layout = html.Div(
    style={"padding": "50px", "fontFamily": "Arial"},
    children=[
        html.H1("html.Base 적용 예제"),

        # 1. 상대 경로 링크 테스트
        html.P([
            "이 링크는 상대 경로입니다: ",
            html.A("데이터 시트 다운로드 (new tab)", href="data.csv"),
            " (내부적으로 '/my-dash-app/data.csv'로 해석됨)"
        ]),

        # 2. 절대 경로 링크 테스트
        html.P([
            "이 링크는 절대 경로입니다: ",
            html.A("Plotly 홈페이지", href="https://plotly.com"),
            " (새 탭에서 열림 - <base>의 target='_blank' 영향)"
        ]),

        # 3. html.A 에서 target 재정의 (base 태그의 target 무시)
        html.P([
            "이 링크는 현재 창에서 열립니다: ",
            html.A(
                "현재 창에서 열기",
                href="https://dash.plotly.com",
                target="_self"   # base 태그의 target='_blank'를 덮어씀
            )
        ])
    ]
)

# 애플리케이션 실행
if __name__ == "__main__":
    # 기본 포트: http://127.0.0.1:8050
    app.run(debug=True)

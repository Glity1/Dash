from dash import Dash, html
import dash_bootstrap_components as dbc # 이 라이브러리가 필요합니다.

# Dash Bootstrap CSS를 사용하여 깔끔한 레이아웃을 구성합니다.
app = Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP]) 

# 🌟 dbc.Row와 dbc.Col을 사용하여 Frameset 구조를 대체합니다. 🌟
app.layout = dbc.Container(
    [
        # 화면을 하나의 행으로 정의
        dbc.Row(
            [
                # 첫 번째 열: 25% 너비 (html.Frame의 왼쪽 25% 대체)
                dbc.Col(
                    html.Div(
                        html.P("왼쪽 메뉴 영역 (25%)"),
                        style={'border': '1px solid gray', 'padding': '10px', 'height': '500px'}
                    ),
                    width=3,  # Bootstrap 그리드는 총 12분할이므로, 3은 25%입니다.
                ),
                
                # 두 번째 열: 나머지 너비 (html.Frame의 * 대체)
                dbc.Col(
                    html.Div(
                        html.H3("오른쪽 메인 콘텐츠 영역 (75%)"),
                        style={'border': '1px solid gray', 'padding': '10px', 'height': '500px'}
                    ),
                    width=9,  # 9는 75%입니다.
                ),
            ],
            # Row가 화면 전체 높이를 차지하도록 설정 (Frameset과 유사한 효과)
            className="h-100", 
        ),
    ],
    fluid=True,  # 컨테이너가 화면 전체 너비를 사용하도록 설정
    className="p-0" # 불필요한 패딩 제거
)

if __name__ == '__main__':
    # dbc가 설치되어 있지 않다면: pip install dash-bootstrap-components
    app.run(debug=True)
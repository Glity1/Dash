# 웹 페이지에서 아랍어나 히브리어처럼 **오른쪽에서 왼쪽(RTL)**으로 읽는 언어와 한국어나 영어처럼 **왼쪽에서 오른쪽(LTR)**으로 
# 읽는 언어가 섞여 있을 때 텍스트의 순서가 엉키는 것을 막아줍니다.

import dash
from dash import html

app = dash.Dash(__name__)

# 전체 레이아웃의 기본 텍스트 방향을 'rtl' (오른쪽에서 왼쪽)로 설정하여 아랍어 환경을 시뮬레이션합니다.
# 이 스타일이 자식 요소에 상속됩니다.
rtl_style = {'direction': 'rtl', 'border': '1px solid black', 'padding': '10px'}

app.layout = html.Div(
    style={'maxWidth': '600px', 'margin': '50px auto'},
    children=[
        html.H3("Base Direction: RTL (오른쪽에서 왼쪽)"),
        
        # 1. html.Bdi를 사용하지 않은 경우 (문제 발생 가능)
        # 주변 RTL 방향의 영향을 받아 '01. Hello User'의 순서가 뒤틀릴 수 있습니다.
        html.Div(
            style=rtl_style,
            children=[
                html.B("❌ Bdi 미사용: "),
                "사용자 점수: 80 - ",
                html.Span(
                    # LTR 텍스트를 RTL 환경에 삽입
                    "Hello_User_A",
                    style={'background-color': '#ffe0e0', 'padding': '2px'}
                )
            ]
        ),
        
        html.Br(),
        
        # 2. html.Bdi를 사용한 경우 (올바른 렌더링)
        # <bdi> 내부의 텍스트는 주변 RTL 방향과 독립적으로 LTR로 올바르게 표시됩니다.
        html.Div(
            style=rtl_style,
            children=[
                html.B("✅ Bdi 사용: "),
                "사용자 점수: 80 - ",
                html.Bdi(
                    # LTR 텍스트를 Bdi로 감싸서 주변 환경과 격리
                    html.Span(
                        "Hello_User_B",
                        style={'background-color': '#e0ffe0', 'padding': '2px'}
                    )
                )
            ]
        ),
        
        html.P(
            "Base Direction: RTL 환경에서 'Hello_User_B' 텍스트는 BDI 덕분에 LTR로 독립적으로 표시됩니다. (실제 효과는 브라우저와 글꼴에 따라 다를 수 있습니다.)",
            style={'direction': 'ltr', 'margin-top': '20px'}
        )
    ]
)

if __name__ == '__main__':
    app.run_server(debug=True)
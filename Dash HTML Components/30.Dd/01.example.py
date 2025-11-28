# 설명 목록(Description List) 내에서 정의 또는 설명(Definition or Description) 부분을 나타내는 데 사용

import dash
from dash import html

app = dash.Dash(__name__)

app.layout = html.Div(
    style={'maxWidth': '600px', 'margin': '50px auto'},
    children=[
        html.H3("html.Dl, html.Dt, html.Dd 컴포넌트 예제 (설명 목록)"),
        
        # 1. 설명 목록 컨테이너
        html.Dl([
            # 첫 번째 용어와 설명
            html.Dt("Dash", style={'fontWeight': 'bold', 'marginTop': '10px'}),
            html.Dd(
                "Python으로 완전히 대화형 웹 분석 앱을 구축하기 위한 생산성 프레임워크입니다. "
                "React를 기반으로 합니다."
            ),
            
            # 두 번째 용어와 설명
            html.Dt("Callback", style={'fontWeight': 'bold', 'marginTop': '10px'}),
            html.Dd(
                "앱의 레이아웃(Input)과 출력(Output)을 연결하여 사용자 상호작용에 따라 "
                "앱의 요소를 동적으로 업데이트하는 메커니즘입니다."
            ),

            # 세 번째 용어와 설명
            html.Dt("DCC", style={'fontWeight': 'bold', 'marginTop': '10px'}),
            html.Dd(
                "Dash Core Components의 약자로, 드롭다운, 슬라이더, 그래프 등 "
                "고수준의 상호작용 요소를 제공합니다."
            )
        ])
    ]
)

if __name__ == '__main__':
    app.run(debug=True)
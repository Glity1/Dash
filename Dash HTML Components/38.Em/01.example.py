# 텍스트에 **강조(Emphasis)**를 주기 위해 사용

import dash
from dash import html

app = dash.Dash(__name__)

app.layout = html.Div(
    style={'maxWidth': '600px', 'margin': '50px auto'},
    children=[
        html.H3("html.Em 컴포넌트 예제 (의미론적 강조)"),
        
        # Em 사용 예시
        html.P([
            "우리는 이 데이터 분석 프로젝트를 ",
            html.Em("오늘"), # Em: 기울임꼴로 표시되며, '오늘'이라는 단어를 강조함.
            "까지 완료해야 합니다. 내일이 아닙니다."
        ]),

        html.P([
            "보고서에 따르면, 모든 사용자가 이 기능을 ",
            html.Em(
                "가장", 
                style={'color': 'red'} # CSS를 통해 시각적 강조를 추가할 수 있음
            ),
            " 중요하다고 생각했습니다."
        ]),
        
        html.Hr(),
        
        html.P([
            "강한 중요성(Strong)과 약한 강조(Em) 비교:",
            html.Br(),
            html.Strong("이것은 절대적으로 중요합니다."), 
            html.Br(),
            "이것은 ", 
            html.Em("약간 더"), 
            " 중요합니다."
        ])
    ]
)

if __name__ == '__main__':
    app.run(debug=True)
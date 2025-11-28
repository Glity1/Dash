# 부모 요소인 <dl>(설명 목록) 내에서 정의되거나 설명되는 용어를 지정합니다. 이는 항상 html.Dd (Description Details, 설명) 컴포넌트와 쌍을 이루어 사용

import dash
from dash import html

app = dash.Dash(__name__)

app.layout = html.Div(
    style={'maxWidth': '600px', 'margin': '50px auto'},
    children=[
        html.H3("html.Dt 컴포넌트 예제 (설명 목록의 용어)"),
        
        html.P("다음은 시각화된 데이터의 주요 속성 목록입니다."),

        # Dl (설명 목록 컨테이너)
        html.Dl(
            style={
                'border': '1px solid #ddd', 
                'padding': '15px', 
                'borderRadius': '5px'
            },
            children=[
                # 1. 용어 (Dt)
                html.Dt(
                    "평균값 (Mean)", 
                    style={'fontWeight': 'bold', 'color': '#007bff', 'marginTop': '10px'}
                ),
                # 1. 설명 (Dd)
                html.Dd(
                    "데이터 분포의 중심 경향을 나타내는 값.",
                    style={'marginLeft': '25px'}
                ),

                # 2. 용어 (Dt)
                html.Dt(
                    "표준편차 (Standard Deviation)", 
                    style={'fontWeight': 'bold', 'color': '#007bff', 'marginTop': '10px'}
                ),
                # 2. 설명 (Dd)
                html.Dd(
                    "데이터가 평균으로부터 얼마나 퍼져 있는지를 나타내는 척도.",
                    style={'marginLeft': '25px'}
                )
            ]
        ),
        
        html.P(html.Em("각 용어(Dt) 뒤에는 해당 용어에 대한 설명(Dd)이 따라옵니다."))
    ]
)

if __name__ == '__main__':
    app.run(debug=True)
# 사용자가 보는 내용과 컴퓨터가 처리하는 데이터 값을 분리하여 명시합니다.

import dash
from dash import html

app = dash.Dash(__name__)

app.layout = html.Div(
    style={'maxWidth': '600px', 'margin': '50px auto'},
    children=[
        html.H3("html.Data 컴포넌트 예제"),
        
        html.P("아래는 제품 식별자와 사용자에게 보이는 이름의 차이를 보여줍니다."),
        
        html.Ul([
            # 1. 제품 ID 예시
            html.Li([
                "제품 코드: ",
                html.Data(
                    "Ultra-Max (최고급)",
                    value="PROD-UM-001A",  # 기계가 읽는 값
                    style={'fontWeight': 'bold', 'color': 'blue'}
                ),
                html.Small(" (내부 ID: PROD-UM-001A)")
            ]),
            
            # 2. 재고 레벨 예시
            html.Li([
                "재고 상태: ",
                html.Data(
                    "재고 낮음",
                    value="STOCK-LOW", # 기계가 읽는 값
                    style={'fontWeight': 'bold', 'color': 'red'}
                ),
                html.Small(" (Value: STOCK-LOW)")
            ]),
            
            # 3. 사용자에게 보이는 날짜 형식과 표준 형식 분리 예시
            html.Li([
                "처리 예정일: ",
                html.Data(
                    "다음 주 월요일",
                    value="2025-12-01",  # 기계가 읽는 표준 날짜 값
                    style={'fontStyle': 'italic'}
                )
            ])
        ])
    ]
)

if __name__ == '__main__':
    app.run(debug=True)
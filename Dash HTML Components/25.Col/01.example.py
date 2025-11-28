# <table> (테이블) 내에서 하나 이상의 열에 대한 공통 속성을 정의하는 데 사용

import dash
from dash import html

app = dash.Dash(__name__)

# 테이블 데이터
data_rows = [
    ['사과', 10, 'A'],
    ['바나나', 25, 'B'],
    ['체리', 5, 'C']
]

app.layout = html.Div(
    style={'maxWidth': '600px', 'margin': '50px auto'},
    children=[
        html.H3("html.Col 컴포넌트 예제 (테이블 열 스타일 지정)"),
        
        html.Table(
            style={'borderCollapse': 'collapse', 'width': '100%', 'textAlign': 'center'},
            children=[
                
                # 1. Colgroup 정의 (Col 컴포넌트들의 컨테이너)
                html.Colgroup([
                    
                    # 2. 첫 번째 Col: 첫 번째 열에만 스타일 적용 (span=1, 기본값)
                    html.Col(
                        style={'backgroundColor': '#f0f0f0', 'width': '30%', 'fontWeight': 'bold'}
                    ),
                    
                    # 3. 두 번째 Col: 두 번째, 세 번째 열에 공통 스타일 적용
                    html.Col(
                        span='2',  # 이 Col 컴포넌트가 2개의 열에 영향을 미친다는 의미
                        style={'backgroundColor': '#e0f7fa', 'width': '70%'}
                    ),
                ]),
                
                # 4. 테이블 헤더
                html.Thead(
                    html.Tr([
                        html.Th('항목'),
                        html.Th('수량'),
                        html.Th('등급')
                    ], style={'borderBottom': '2px solid #333'})
                ),
                
                # 5. 테이블 본문
                html.Tbody([
                    html.Tr([
                        html.Td(cell, style={'border': '1px solid #ccc'}) for cell in row
                    ]) for row in data_rows
                ])
            ]
        )
    ]
)

if __name__ == '__main__':
    app.run(debug=True)
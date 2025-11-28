# (테이블) 내에서 **열 그룹(Group of Columns)**을 명시적으로 정의
# 테이블 내의 여러 열을 그룹으로 묶고, 이 그룹에 속한 열들에 **공통된 속성(스타일, 너비 등)**을 한 번에 적용할 수 있도록 합니다.

import dash
from dash import html

app = dash.Dash(__name__)

# 테이블 데이터
data_rows = [
    ['2023', 100, 50, 50],
    ['2024', 120, 60, 60]
]

app.layout = html.Div(
    style={'maxWidth': '700px', 'margin': '50px auto'},
    children=[
        html.H3("html.Colgroup 컴포넌트 예제"),
        
        html.Table(
            style={'borderCollapse': 'collapse', 'width': '100%', 'textAlign': 'center'},
            children=[
                
                # 1. 캡션 (선택 사항)
                html.Caption("연도별 상반기 및 하반기 실적"),
                
                # 2. Colgroup 정의 (열 그룹핑)
                html.Colgroup([
                    
                    # Col 1: 첫 번째 열 (연도) - 고정 배경
                    html.Col(
                        style={'backgroundColor': '#ddd', 'width': '20%'}
                    ),
                    
                    # Col 2: 두 번째와 세 번째 열 (상반기/하반기) - 주황색 계열 배경 (span='2')
                    html.Col(
                        span='2', # 🚨 두 개의 열에 적용
                        style={'backgroundColor': '#ffe0b2'} 
                    ),
                    
                    # Col 3: 네 번째 열 (연간 합계) - 녹색 계열 배경
                    html.Col(
                        style={'backgroundColor': '#c8e6c9'}
                    ),
                ]),
                
                # 3. 테이블 헤더
                html.Thead(
                    html.Tr([
                        html.Th('연도'),
                        html.Th('상반기'),
                        html.Th('하반기'),
                        html.Th('연간 합계')
                    ], style={'borderBottom': '2px solid #333'})
                ),
                
                # 4. 테이블 본문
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
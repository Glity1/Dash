# HTML <table> (테이블) 요소의 제목이나 설명을 정의하는 데 사용

import dash
from dash import html

app = dash.Dash(__name__)

# 데이터 정의 (테이블에 들어갈 내용)
data = [
    {'도시': '서울', '인구(백만)': 9.7},
    {'도시': '부산', '인구(백만)': 3.4},
    {'도시': '인천', '인구(백만)': 3.0}
]

# 테이블의 행을 생성하는 함수
def generate_table_body(data):
    # 헤더 생성
    header = html.Thead(
        html.Tr([html.Th(col) for col in data[0].keys()])
    )
    
    # 바디(내용) 생성
    body = html.Tbody([
        html.Tr([
            html.Td(row[col]) for col in row.keys()
        ]) for row in data
    ])
    
    return [header, body]

app.layout = html.Div(
    style={'maxWidth': '600px', 'margin': '50px auto'},
    children=[
        html.H3("html.Caption 컴포넌트 예제"),
        
        # Table 컴포넌트 시작
        html.Table(
            style={'borderCollapse': 'collapse', 'width': '100%'},
            children=[
                # 1. 캡션 (Caption) : 반드시 Table의 첫 번째 자식이어야 합니다.
                html.Caption(
                    "표 1: 주요 도시별 인구 현황 (2024년 기준)",
                    style={
                        'captionSide': 'top',  # 캡션을 표 상단에 배치
                        'fontSize': '1.2em',
                        'fontWeight': 'bold',
                        'padding': '10px 0'
                    }
                ),
                
                # 2. 테이블 본문과 헤더
                *generate_table_body(data)
            ]
        )
    ]
)

if __name__ == '__main__':
    app.run(debug=True)
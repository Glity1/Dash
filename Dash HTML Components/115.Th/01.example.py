# 이 코드는 Dash에서 html.Th를 사용해 "가장 기본적인 헤더 행이 있는 표"를 만드는 예제입니다.
# 목적: Th가 표에서 열 이름(헤더 셀)을 표현한다는 점과,
#       Thead/Tbody/Tr/Td와 어떻게 함께 사용되는지 구조를 이해하도록 돕기 위함입니다.

from dash import Dash, html

# 1. 예제 데이터 정의 (학생 이름, 과목, 점수)
columns = ["이름", "과목", "점수"]
rows = [
    ["민수", "수학", 95],
    ["지영", "영어", 88],
    ["현우", "과학", 76],
]

# 2. 테이블 만드는 함수
def make_table(columns, rows):
    # (1) 헤더 영역: Thead 안에 Tr, 그 안에 Th들
    thead = html.Thead(
        html.Tr([
            html.Th(col, style={"border": "1px solid #ccc", "padding": "4px"})
            for col in columns
        ])
    )

    # (2) 본문 영역: Tbody 안에 여러 Tr, 각 Tr 안에 Td 셀들
    tbody = html.Tbody([
        html.Tr([
            html.Td(cell, style={"border": "1px solid #ccc", "padding": "4px"})
            for cell in row
        ])
        for row in rows
    ])

    # (3) Table: Thead + Tbody
    return html.Table(
        children=[thead, tbody],
        style={
            "borderCollapse": "collapse",
            "width": "50%",
        }
    )

# 3. Dash 앱 생성
app = Dash(__name__)

# 4. 레이아웃 정의
app.layout = html.Div(
    style={"padding": "40px"},
    children=[
        html.H3("예제 1: html.Th로 헤더 행 만들기"),
        html.P("윗줄(이름/과목/점수)은 html.Th로 만든 헤더 셀입니다."),
        make_table(columns, rows),
    ],
)

# 5. 앱 실행
if __name__ == "__main__":
    app.run(debug=True)

# html.Tr는 표에서 한 줄(row) 을 만드는 컴포넌트입니다.

# 이 코드는 html.Tr을 사용해서 "학생 성적표" 형태의 기본 표를 만드는 예제입니다.
# 목적: Tr가 표에서 한 행(row)을 나타내며, 그 안에 Th/Td 셀들이 children으로 들어간다는 구조를
#       Thead/Tbody와 함께 직관적으로 이해하도록 돕기 위함입니다.

from dash import Dash, html

# 1. 예제 데이터 (학생 이름 / 과목 / 점수)
columns = ["이름", "과목", "점수"]
rows = [
    ["민수", "수학", 95],
    ["지영", "영어", 88],
    ["현우", "과학", 76],
]

def make_table(columns, rows):
    # (1) 헤더 영역: Thead 안에 Tr 한 줄, 그 안에 Th 셀들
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

    # (3) Table: Thead + Tbody 조합
    return html.Table(
        children=[thead, tbody],
        style={
            "borderCollapse": "collapse",
            "width": "50%",
        },
    )

# 2. Dash 앱 생성
app = Dash(__name__)

# 3. 레이아웃
app.layout = html.Div(
    style={"padding": "40px"},
    children=[
        html.H3("예제 1: html.Tr로 기본 표 만들기"),
        html.P("윗줄은 헤더(Th), 아래 줄들은 데이터 행(Tr + Td)입니다."),
        make_table(columns, rows),
    ],
)

# 4. 실행
if __name__ == "__main__":
    app.run(debug=True)

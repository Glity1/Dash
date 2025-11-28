# 이 코드는 Dash의 html.Table, html.Thead, html.Tbody, html.Tr, html.Th, html.Td를 사용해
# "아주 작은 정적 표"를 만드는 예제입니다.
# 목적: Pandas 없이 파이썬 리스트만으로 HTML 표 구조를 이해하고,
#       html.Table의 children 구조(헤더/본문/행/셀)를 눈에 익히기 위함입니다.

from dash import Dash, html

# 1. 샘플 데이터: 파이썬 리스트로 단순하게 준비
#    - columns: 표의 헤더(열 이름)
#    - rows: 각 행 데이터
columns = ["과목", "점수", "비고"]
rows = [
    ["수학", 95, "상"],
    ["영어", 88, "중"],
    ["과학", 76, "하"],
]

# 2. 테이블 레이아웃을 만드는 함수
def generate_simple_table(columns, rows):
    # Thead: 머리(헤더) 한 줄
    table_header = html.Thead(
        html.Tr([html.Th(col) for col in columns])
    )

    # Tbody: 본문(데이터 행들)
    table_body = html.Tbody([
        html.Tr([
            html.Td(cell) for cell in row
        ]) for row in rows
    ])

    # Table: 전체 표 틀 + 약간의 스타일 (테두리 보이게)
    return html.Table(
        children=[table_header, table_body],
        style={
            "borderCollapse": "collapse",
            "width": "50%",
        }
    )

# 3. Dash 앱 생성
app = Dash(__name__)

# 4. 앱 레이아웃 정의: 제목 + 테이블
app.layout = html.Div(
    style={"padding": "40px"},
    children=[
        html.H3("예제 1: 간단한 정적 HTML 테이블"),
        generate_simple_table(columns, rows),
    ],
)

# 5. 앱 실행
if __name__ == "__main__":
    app.run(debug=True)



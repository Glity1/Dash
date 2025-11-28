# 이 코드는 Dash에서 html.Tbody에 id를 부여하고,
# Dropdown 선택에 따라 Tbody의 children(행들)을 동적으로 바꾸는 예제입니다.
# 목적: Tbody를 "표 본문만 업데이트하는 영역"으로 사용해,
#       데이터 필터링/갱신을 직관적으로 이해할 수 있도록 하는 데 있습니다.

from dash import Dash, html, dcc, Input, Output

# 1. 간단한 학생 성적 데이터
students = [
    {"name": "민수", "subject": "수학", "score": 95},
    {"name": "지영", "subject": "영어", "score": 88},
    {"name": "현우", "subject": "과학", "score": 76},
    {"name": "수진", "subject": "국어", "score": 82},
]

# 2. 특정 조건에 맞는 행(html.Tr 리스트)을 만들어주는 함수
def make_rows(data):
    return [
        html.Tr([
            html.Td(row["name"]),
            html.Td(row["subject"]),
            html.Td(row["score"]),
        ])
        for row in data
    ]

# 3. Dash 앱 생성
app = Dash(__name__)

# 4. 레이아웃 정의
app.layout = html.Div(
    style={"padding": "40px"},
    children=[
        html.H3("예제 2: html.Tbody를 콜백으로 동적으로 업데이트"),
        dcc.Dropdown(
            id="score-filter",
            options=[
                {"label": "전체 학생", "value": "all"},
                {"label": "80점 이상만", "value": "80up"},
                {"label": "90점 이상만", "value": "90up"},
            ],
            value="all",
            clearable=False,
            style={"width": "200px", "marginBottom": "20px"},
        ),
        html.Table(
            style={"borderCollapse": "collapse", "width": "60%"},
            children=[
                # 헤더는 고정
                html.Thead(
                    html.Tr([
                        html.Th("이름"),
                        html.Th("과목"),
                        html.Th("점수"),
                    ])
                ),
                # 여기가 동적으로 바뀔 부분 → id 필수
                html.Tbody(
                    id="score-tbody",
                    children=make_rows(students)  # 초기에는 전체 학생
                ),
            ],
        ),
    ],
)

# 5. 콜백: Dropdown 선택에 따라 Tbody의 children을 변경
@app.callback(
    Output("score-tbody", "children"),
    Input("score-filter", "value"),
)
def update_tbody(filter_value):
    # (1) 필터 값에 따라 데이터 가공
    if filter_value == "80up":
        filtered = [s for s in students if s["score"] >= 80]
    elif filter_value == "90up":
        filtered = [s for s in students if s["score"] >= 90]
    else:  # "all"
        filtered = students

    # (2) 가공된 데이터로 html.Tr 리스트 생성
    return make_rows(filtered)

# 6. 개발 서버 실행
if __name__ == "__main__":
    app.run(debug=True)

# 이 코드는 html.Th의 scope, colSpan, n_clicks를 함께 사용해
# "그룹 헤더 + 클릭 이벤트"를 구현하는 예제입니다.
# 목적: Th가 열 헤더로서 역할(범위 지정, 셀 병합)을 할 수 있고,
#       n_clicks를 통해 어떤 헤더가 클릭되었는지 확인하는 방법을 익히기 위함입니다.

from dash import Dash, html, Input, Output

app = Dash(__name__)

app.layout = html.Div(
    style={"padding": "40px"},
    children=[
        html.H3("예제 2: html.Th 그룹 헤더 + 클릭 카운트"),

        html.Table(
            style={"borderCollapse": "collapse", "width": "60%"},
            children=[
                # (1) 첫 번째 헤더 행: 전체를 묶는 큰 제목 (colSpan 사용)
                html.Thead([
                    html.Tr([
                        html.Th(
                            "학생 성적표",
                            colSpan=3,  # 아래 열 3개를 묶는 헤더
                            style={
                                "border": "1px solid #666",
                                "padding": "6px",
                                "textAlign": "center",
                                "backgroundColor": "#f0f0f0",
                                "fontWeight": "bold",
                            },
                        )
                    ]),
                    # (2) 두 번째 헤더 행: 실제 열 이름 (각 열 헤더)
                    html.Tr([
                        html.Th(
                            "이름",
                            id="th-name",
                            scope="col",  # 이 헤더가 '열(col)' 전체에 해당 :contentReference[oaicite:6]{index=6}
                            style={"border": "1px solid #ccc", "padding": "4px", "cursor": "pointer"},
                        ),
                        html.Th(
                            "과목",
                            id="th-subject",
                            scope="col",
                            style={"border": "1px solid #ccc", "padding": "4px", "cursor": "pointer"},
                        ),
                        html.Th(
                            "점수",
                            id="th-score",
                            scope="col",
                            style={"border": "1px solid #ccc", "padding": "4px", "cursor": "pointer"},
                        ),
                    ]),
                ]),

                # (3) 본문 영역: 간단한 데이터 몇 줄
                html.Tbody([
                    html.Tr([
                        html.Td("민수",   style={"border": "1px solid #ccc", "padding": "4px"}),
                        html.Td("수학",   style={"border": "1px solid #ccc", "padding": "4px"}),
                        html.Td(95,      style={"border": "1px solid #ccc", "padding": "4px", "textAlign": "right"}),
                    ]),
                    html.Tr([
                        html.Td("지영",   style={"border": "1px solid #ccc", "padding": "4px"}),
                        html.Td("영어",   style={"border": "1px solid #ccc", "padding": "4px"}),
                        html.Td(88,      style={"border": "1px solid #ccc", "padding": "4px", "textAlign": "right"}),
                    ]),
                    html.Tr([
                        html.Td("현우",   style={"border": "1px solid #ccc", "padding": "4px"}),
                        html.Td("과학",   style={"border": "1px solid #ccc", "padding": "4px"}),
                        html.Td(76,      style={"border": "1px solid #ccc", "padding": "4px", "textAlign": "right"}),
                    ]),
                ]),
            ],
        ),

        html.Br(),
        html.Div(id="header-click-output", style={"fontWeight": "bold"}),
    ],
)

# (4) 콜백: 각 헤더 Th의 n_clicks를 입력으로 받아서 출력 문구 만들기
@app.callback(
    Output("header-click-output", "children"),
    Input("th-name", "n_clicks"),
    Input("th-subject", "n_clicks"),
    Input("th-score", "n_clicks"),
)
def show_header_clicks(n_name, n_subject, n_score):
    # None을 0으로 처리 (아직 한 번도 안 눌렸으면 None)
    n_name = n_name or 0
    n_subject = n_subject or 0
    n_score = n_score or 0

    # 아무 헤더도 클릭된 적이 없다면 안내 문구
    if n_name + n_subject + n_score == 0:
        return "위의 열 제목(헤더)을 클릭해 보세요. 각 헤더의 클릭 횟수를 보여드립니다."

    # 각 헤더별 클릭 횟수 표시
    return f"이름 헤더 클릭: {n_name}회 | 과목 헤더 클릭: {n_subject}회 | 점수 헤더 클릭: {n_score}회"

if __name__ == "__main__":
    app.run(debug=True)

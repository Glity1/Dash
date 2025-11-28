# 이 코드는 html.Td의 n_clicks 속성을 사용해
# 셀을 클릭하면 선택한 과목을 화면에 표시하는 예제입니다.
# 목적: Td도 클릭 이벤트를 가질 수 있고, Dash 콜백의 입력으로 활용할 수 있음을 보여줍니다.

from dash import Dash, html, Output, Input

app = Dash(__name__)

app.layout = html.Div(
    style={"padding": "40px"},
    children=[
        html.H3("예제 3: html.Td 클릭 이벤트 (n_clicks)"),

        html.Table(
            style={"borderCollapse": "collapse", "width": "40%"},
            children=[
                html.Thead(
                    html.Tr([
                        html.Th("시간"),
                        html.Th("과목"),
                    ])
                ),
                html.Tbody([
                    html.Tr([
                        html.Td("1교시"),
                        html.Td("수학", id="cell-math"),
                    ]),
                    html.Tr([
                        html.Td("2교시"),
                        html.Td("영어", id="cell-english"),
                    ]),
                    html.Tr([
                        html.Td("3교시"),
                        html.Td("과학", id="cell-science"),
                    ]),
                ]),
            ],
        ),

        html.Br(),
        html.Div(id="clicked-subject-output", style={"fontWeight": "bold"}),
    ],
)

# 콜백: 어떤 셀을 클릭했는지에 따라 출력 문구 변경
@app.callback(
    Output("clicked-subject-output", "children"),
    Input("cell-math", "n_clicks"),
    Input("cell-english", "n_clicks"),
    Input("cell-science", "n_clicks"),
)
def display_clicked_subject(n_math, n_english, n_science):
    # 각 셀의 n_clicks가 None이면 0으로 처리
    n_math = n_math or 0
    n_english = n_english or 0
    n_science = n_science or 0

    # 아무것도 클릭하지 않은 경우
    if n_math + n_english + n_science == 0:
        return "셀을 클릭해보세요."

    # 가장 많이 클릭된 셀을 기준으로 선택된 과목 표시
    max_clicks = max(n_math, n_english, n_science)
    if max_clicks == n_math:
        subject = "수학"
    elif max_clicks == n_english:
        subject = "영어"
    else:
        subject = "과학"

    return f"가장 최근에(또는 많이) 클릭한 과목: {subject}"

if __name__ == "__main__":
    app.run(debug=True)

# 이 코드는 html.U의 n_clicks 속성을 사용해서
# 밑줄 친 용어를 클릭하면 해당 용어에 대한 설명을 아래에 보여주는 예제입니다.
# 목적: U 컴포넌트를 "특별한 용어/주석이 있는 텍스트"로 표시하고,
#       사용자가 클릭했을 때 Dash 콜백(n_clicks)을 활용해 추가 설명을 제공하는 패턴을 익히는 것입니다.

from dash import Dash, html, Input, Output, callback

app = Dash(__name__)

app.layout = html.Div(
    style={"padding": "40px", "fontFamily": "sans-serif"},
    children=[
        html.H3("예제 2: 밑줄 용어 클릭 시 설명 표시하기"),

        html.P(
            [
                "머신러닝에서는 ",
                html.U(
                    "오버피팅(overfitting)",
                    id="term-overfitting",
                    # 클릭 가능한 느낌을 주기 위한 스타일을 inline 으로 지정
                    style={
                        "textDecoration": "underline",
                        "textDecorationColor": "#0074D9",
                        "cursor": "pointer",
                    },
                ),
                " 이라는 개념이 자주 등장합니다.",
            ],
            style={"fontSize": "18px"},
        ),

        html.P(
            "밑줄 친 용어를 클릭하면 아래에 설명이 표시됩니다.",
            style={"color": "#555"},
        ),

        html.Hr(),

        html.Div(id="term-description", style={"marginTop": "10px"}),
    ],
)

@callback(
    Output("term-description", "children"),
    Input("term-overfitting", "n_clicks"),
)
def show_term_description(n_clicks):
    # 아직 한 번도 클릭하지 않았으면 안내 문구
    if not n_clicks:
        return "아직 용어를 클릭하지 않았습니다."

    # 한 번 이상 클릭한 경우, 용어에 대한 간단한 설명 표시
    return html.Div(
        children=[
            html.Strong("오버피팅(overfitting)이란?"),
            html.P(
                "모델이 학습 데이터에 과도하게 맞춰져서, "
                "새로운 데이터(테스트 데이터)에서는 성능이 떨어지는 현상을 말합니다."
            ),
            html.P(
                f"(이 용어를 {n_clicks}번 클릭했습니다.)",
                style={"color": "#888", "fontSize": "12px"},
            ),
        ]
    )

if __name__ == "__main__":
    app.run(debug=True)


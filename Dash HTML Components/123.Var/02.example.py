# 이 코드는 길이(l), 너비(w), 높이(h)를 슬라이더로 조정하고,
# html.Var를 사용해 "변수 이름 + 현재 값"을 함께 보여주는 예제입니다.
# 목적: Var를 수식 설명에 쓰는 것 + Dash 콜백(dcc.Slider)과 조합해서
#       변수 값이 바뀔 때마다 재계산된 결과를 직관적으로 보여주는 패턴을 익히는 것입니다.

from dash import Dash, html, dcc, Input, Output, callback

app = Dash(__name__)

app.layout = html.Div(
    style={"padding": "40px", "fontFamily": "sans-serif", "lineHeight": "1.8"},
    children=[
        html.H3("예제 2: html.Var + 슬라이더로 부피 계산 대화형 예제"),

        html.P("슬라이더로 상자의 길이(l), 너비(w), 높이(h)를 조정해 보세요. "
               "아래 수식과 부피 값이 함께 업데이트됩니다."),

        # --- 슬라이더 영역 ---
        html.Div(
            style={"maxWidth": "500px"},
            children=[
                html.Label(["길이 ", html.Var("l"), " (cm)"]),
                dcc.Slider(
                    id="slider-l",
                    min=1, max=20, step=1, value=10,
                    marks={i: str(i) for i in range(1, 21, 5)},
                ),
                html.Br(),

                html.Label(["너비 ", html.Var("w"), " (cm)"]),
                dcc.Slider(
                    id="slider-w",
                    min=1, max=20, step=1, value=8,
                    marks={i: str(i) for i in range(1, 21, 5)},
                ),
                html.Br(),

                html.Label(["높이 ", html.Var("h"), " (cm)"]),
                dcc.Slider(
                    id="slider-h",
                    min=1, max=20, step=1, value=5,
                    marks={i: str(i) for i in range(1, 21, 5)},
                ),
            ],
        ),

        html.Hr(),

        # 수식 및 결과를 보여줄 영역
        html.Div(id="volume-output"),
    ],
)

@callback(
    Output("volume-output", "children"),
    Input("slider-l", "value"),
    Input("slider-w", "value"),
    Input("slider-h", "value"),
)
def update_volume(l, w, h):
    volume = l * w * h  # 간단한 부피 계산

    return html.Div(
        children=[
            html.P([
                "현재 선택된 값: ",
                html.Var("l"), " = ", f"{l} cm, ",
                html.Var("w"), " = ", f"{w} cm, ",
                html.Var("h"), " = ", f"{h} cm",
            ]),
            html.P([
                "공식: ",
                html.Var("V"),
                " = ",
                html.Var("l"),
                " × ",
                html.Var("w"),
                " × ",
                html.Var("h"),
            ]),
            html.P([
                "계산: ",
                html.Var("V"),
                " = ",
                f"{l} × {w} × {h} = ",
                html.Strong(f"{volume} cm³"),
            ], style={"marginTop": "8px"}),
        ]
    )

if __name__ == "__main__":
    app.run(debug=True)

# 이 코드는 dcc.Slider로 텍스트 박스의 width를 조절하면서,
# html.Wbr가 긴 단어 안에서 줄바꿈 기회를 제공하는 모습을 시각적으로 확인하는 예제입니다.
# 수정 사항:
#   - dcc.Slider에 style을 직접 주지 않고, 바깥 html.Div에 style을 줍니다.
#   - app = Dash(__name__) 선언을 한 번만 사용하도록 정리했습니다.

from dash import Dash, html, dcc, Input, Output, callback

# 독일어 긴 단어 예시 (MDN에서도 비슷한 예시 사용)
PARTS = ["Fernstraßen", "bau", "privat", "finanzierungs", "gesetz"]

def make_wbr_word():
    """
    "Fernstraßen<wbr>bau<wbr>privat<wbr>finanzierungs<wbr>gesetz" 구조를
    Dash의 children 리스트로 만드는 함수입니다.
    """
    children = []
    for i, part in enumerate(PARTS):
        children.append(part)
        if i < len(PARTS) - 1:
            children.append(html.Wbr())  # 줄바꿈 가능 위치
    return children

app = Dash(__name__)

app.layout = html.Div(
    style={"padding": "40px", "fontFamily": "sans-serif"},
    children=[
        html.H3("예제 2: 슬라이더로 폭을 줄이며 Wbr 줄바꿈 확인하기"),

        html.P("슬라이더로 박스 폭을 줄여 보면서, "
               "Wbr가 있는 긴 단어가 어떻게 줄바꿈되는지 확인해 보세요."),

        # ⬇⬇ 여기서부터가 핵심: Slider에 style을 직접 주지 않고 Div로 감싸서 Div에 style을 줍니다.
        html.Div(
            style={"maxWidth": "400px", "marginBottom": "20px"},
            children=[
                dcc.Slider(
                    id="width-slider",
                    min=120,
                    max=400,
                    step=10,
                    value=260,
                    marks={i: f"{i}px" for i in range(120, 401, 80)},
                    tooltip={"placement": "bottom", "always_visible": False},
                )
            ],
        ),

        html.Div(id="word-box"),
    ],
)

@callback(
    Output("word-box", "children"),
    Input("width-slider", "value"),
)
def update_box_width(width):
    return html.Div(
        style={
            "border": "1px dashed #999",
            "padding": "10px",
            "width": f"{width}px",
            "fontSize": "18px",
            "lineHeight": "1.4",
            "backgroundColor": "#fafafa",
        },
        children=[
            html.P(
                "Wbr로 줄바꿈 기회를 넣은 긴 단어:",
                style={"marginTop": 0, "marginBottom": "8px"},
            ),
            html.P(
                make_wbr_word(),  # Fernstraßen<wbr>bau<wbr>privat... 구조
                style={"margin": 0},
            ),
        ],
    )

if __name__ == "__main__":
    app.run(debug=True)

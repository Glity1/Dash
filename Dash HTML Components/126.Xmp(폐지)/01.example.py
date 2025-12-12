# html.Xmp는 “옛날 HTML에서 쓰던 코드 예제용/Raw 텍스트용 박스”를 위한 태그를 그대로 래핑한 것
# 하지만 실제 서비스 코드에 새로 쓰는 건 권장되지 않는다
# 현대적인 대체는 html.Pre + html.Code, 또는 dcc.Markdown 이 표준적인 선택


# 이 코드는 html.Xmp를 사용해서 여러 줄 텍스트와 HTML 태그 문자열을
# '있는 그대로(모노스페이스, 줄바꿈/공백 유지)' 보여주는 예제입니다.
# 목적: Xmp가 일반 Div와 달리 공백·개행을 그대로 렌더링하며,
#       실제 HTML에서는 obsolete 요소라서 학습/디버깅 정도에만 쓰고
#       실서비스에서는 html.Pre / html.Code를 사용하는 것이 좋다는 점을 이해하는 것입니다.

from dash import Dash, html

app = Dash(__name__)

# 여러 줄 + HTML 태그 문자열 + 공백이 섞인 예시 텍스트
sample_text = """<div class="box">
    <p>Hello &lt;Dash&gt;!</p>
    <span>여기는    공백이    여러 개 있습니다.</span>
</div>"""

app.layout = html.Div(
    style={"padding": "40px", "fontFamily": "sans-serif"},
    children=[
        html.H3("예제 1: html.Div vs html.Xmp vs html.Pre 비교"),

        html.P("같은 문자열을 각각 Div / Xmp / Pre로 감싸서 어떻게 표시되는지 비교합니다."),

        html.Div(
            style={
                "display": "grid",
                "gridTemplateColumns": "repeat(3, 1fr)",
                "gap": "20px",
                "marginTop": "20px",
            },
            children=[
                # 1) 일반 Div
                html.Div(
                    style={
                        "border": "1px solid #ccc",
                        "padding": "10px",
                        "fontSize": "12px",
                        "height": "160px",
                        "overflow": "auto",
                    },
                    children=[
                        html.Strong("1) html.Div"),
                        html.Hr(),
                        # 일반 Div는 기본적으로 줄바꿈/공백이 많이 축약되어 보입니다.
                        sample_text,
                    ],
                ),

                # 2) Xmp (obsolete 요소)
                html.Div(
                    style={
                        "border": "1px solid #ccc",
                        "padding": "10px",
                        "fontSize": "12px",
                        "height": "160px",
                        "overflow": "auto",
                    },
                    children=[
                        html.Strong("2) html.Xmp (obsolete)"),
                        html.Hr(),
                        # Xmp는 원래 HTML에서 '태그를 해석하지 않고'
                        # 고정폭 글꼴 + 공백/줄바꿈을 유지하도록 설계된 요소입니다.
                        html.Xmp(sample_text),
                    ],
                ),

                # 3) Pre (실제 권장 대체 요소)
                html.Div(
                    style={
                        "border": "1px solid #ccc",
                        "padding": "10px",
                        "fontSize": "12px",
                        "height": "160px",
                        "overflow": "auto",
                    },
                    children=[
                        html.Strong("3) html.Pre (권장되는 대체 요소)"),
                        html.Hr(),
                        # MDN에서는 xmp 대신 pre/code를 사용할 것을 권장합니다.
                        html.Pre(sample_text),
                    ],
                ),
            ],
        ),

        html.P(
            "※ 실제 HTML 표준과 MDN에서는 <xmp> 요소는 더 이상 사용하지 말라고 권장하며, "
            "<pre> 또는 상황에 따라 <code> 요소를 대신 쓰라고 안내합니다."
        ),
    ],
)

if __name__ == "__main__":
    app.run(debug=True)

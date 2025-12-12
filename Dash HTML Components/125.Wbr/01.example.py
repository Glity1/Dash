# html.Wbr는 HTML <wbr> 태그를 감싼 컴포넌트로,
# “여기쯤에서 줄바꿈이 나면 괜찮다”라는 힌트를 브라우저에 주는 요소예요.
# 눈에 보이는 글자는 아무 변화가 없지만, 긴 단어·URL을 줄바꿈하기 쉽게 만들어 줍니다.

# 이 코드는 Dash에서 html.Wbr를 사용해
# "긴 URL"을 줄바꿈하기 좋은 위치에서 끊을 수 있도록 힌트를 주는 예제입니다.
# 목적: Wbr가 실제로 화면에 문자를 추가하진 않지만, 긴 텍스트 안에서
#       "여기서 줄을 바꿔도 된다"는 위치를 표시해주는 역할을 한다는 것을 눈으로 확인하는 데 있습니다.

from dash import Dash, html

app = Dash(__name__)

LONG_URL = (
    "http://this.is.a.really.long.example.com"
    "/With/deeper/level/pages"
    "/deeper/level/pages"
    "/deeper/level/pages"
)

app.layout = html.Div(
    style={"padding": "40px", "fontFamily": "sans-serif"},
    children=[
        html.H3("예제 1: 긴 URL에 html.Wbr로 줄바꿈 기회 넣기"),

        html.P("아래 두 박스는 같은 URL을 보여주지만, 두 번째는 Wbr를 넣어둔 버전입니다."),
        html.P("박스 폭이 좁을수록 차이가 더 잘 보입니다."),

        html.Div(
            style={
                "display": "flex",
                "gap": "20px",
                "marginTop": "20px",
            },
            children=[
                # 왼쪽: Wbr 없이 그냥 긴 문자열
                html.Div(
                    style={
                        "border": "1px dashed #999",
                        "padding": "10px",
                        "width": "220px",
                        "fontSize": "12px",
                        "wordWrap": "normal",   # 기본 줄바꿈 규칙
                        "overflowWrap": "normal",
                    },
                    children=[
                        html.Strong("1) Wbr 없음"),
                        html.Br(),
                        LONG_URL,
                    ],
                ),

                # 오른쪽: Wbr를 넣어서 점(.) 앞뒤에서 줄을 바꿀 수 있도록 처리
                html.Div(
                    style={
                        "border": "1px dashed #999",
                        "padding": "10px",
                        "width": "220px",
                        "fontSize": "12px",
                        "wordWrap": "normal",
                        "overflowWrap": "normal",
                    },
                    children=[
                        html.Strong("2) Wbr 사용"),
                        html.Br(),
                        html.P(
                            [
                                "http://this",
                                html.Wbr(), ".is",
                                html.Wbr(), ".a",
                                html.Wbr(), ".really",
                                html.Wbr(), ".long",
                                html.Wbr(), ".example",
                                html.Wbr(), ".com/With",
                                html.Wbr(), "/deeper",
                                html.Wbr(), "/level",
                                html.Wbr(), "/pages",
                                html.Wbr(), "/deeper",
                                html.Wbr(), "/level",
                                html.Wbr(), "/pages",
                            ],
                            style={"margin": 0},
                        ),
                    ],
                ),
            ],
        ),

        html.P(
            "※ Wbr는 줄바꿈 위치를 '허용'만 할 뿐, 하이픈(-) 같은 문자를 추가하지는 않습니다. "
            "줄이 바뀔 때만 하이픈을 보이고 싶다면 &shy; (soft hyphen)를 사용합니다."
        ),
    ],
)

if __name__ == "__main__":
    app.run(debug=True)

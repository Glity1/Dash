# html.Var는 HTML <var> 태그를 감싼 컴포넌트로,
# 수식이나 코드에서 “변수 이름”을 표시할 때 쓰입니다.

# 이 코드는 html.Var를 사용해서 수식 설명 글 안에서
# "변수 이름(l, w, h, V)"을 의미 있게 표시하는 간단한 예제입니다.
# 목적: Var가 단순 이탤릭 꾸미기가 아니라, 수학/프로그래밍에서
#       "이 부분은 변수 이름이다"라는 의미를 표현할 때 쓴다는 점을 익히는 것입니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div(
    style={"padding": "40px", "fontFamily": "sans-serif", "lineHeight": "1.8"},
    children=[
        html.H3("예제 1: html.Var로 수식의 변수 이름 표시하기"),

        html.P("상자의 부피 공식 예시입니다."),

        # 수식: V = l × w × h
        html.P([
            "상자의 부피 ",
            html.Var("V", style={"fontWeight": "bold"}),
            " 는 길이 ",
            html.Var("l"),
            ", 너비 ",
            html.Var("w"),
            ", 높이 ",
            html.Var("h"),
            " 의 곱으로 나타낼 수 있습니다: ",
            html.Var("V"),
            " = ",
            html.Var("l"),
            " × ",
            html.Var("w"),
            " × ",
            html.Var("h"),
            ".",
        ]),

        html.P(
            "여기서 ",
            style={"marginTop": "10px"},
        ),

        html.Ul(
            style={"paddingLeft": "20px"},
            children=[
                html.Li([
                    html.Var("l"),
                    " : length (길이, cm 등 단위)"
                ]),
                html.Li([
                    html.Var("w"),
                    " : width (너비)"
                ]),
                html.Li([
                    html.Var("h"),
                    " : height (높이)"
                ]),
                html.Li([
                    html.Var("V"),
                    " : volume (부피)"
                ]),
            ]
        ),

        html.P(
            "※ ",
            style={"marginTop": "10px"},
        ),
        html.P([
            "※ ",
            html.Var("l"),
            ", ",
            html.Var("w"),
            ", ",
            html.Var("h"),
            " 를 그냥 글자로 쓰는 것도 가능하지만, ",
            "html.Var를 쓰면 HTML 입장에서 '이건 수식의 변수 이름'이라는 의미를 갖게 됩니다."
        ]),
    ],
)

if __name__ == "__main__":
    app.run(debug=True)

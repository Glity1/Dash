# html.U는 HTML <u> 태그를 감싼 컴포넌트예요.
# 기본적으로 “밑줄처럼 표시되는, 특별한 의미가 있는 텍스트 조각”을 나타냅니다. 
# 단순히 예쁘게 밑줄 긋는 용도라기보다는, “오타 표시, 특수 용어 표시” 같은 주석(Annotation) 느낌

# 이 코드는 html.U를 사용해서 문장 안의 맞춤법 오류를
# "빨간 물결 밑줄"처럼 표시하는 간단 예제입니다.
# 목적: U 컴포넌트의 기본 사용법(일부 텍스트에 의미 있는 밑줄/주석을 다는 법)을
#       Dash에서 에러 없이 실행 가능한 형태로 익히는 것입니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div(
    style={"padding": "40px", "fontFamily": "sans-serif"},
    children=[
        html.H3("예제 1: html.U로 맞춤법 오류 표시하기"),

        html.P(
            [
                "아래 문장에서 ",
                html.U(
                    "맞춤법이 틀린 단어",
                    # inline style 로 밑줄 스타일 지정
                    style={
                        "textDecoration": "red wavy underline",  # 빨간 물결 밑줄
                    },
                ),
                "를 빨간 물결 밑줄로 표시해 보겠습니다.",
            ]
        ),

        html.Br(),

        html.P(
            [
                "예시 문장: ",
                "이 문장은 ",
                html.U(
                    "틀린맞춤뻡",
                    style={"textDecoration": "red wavy underline"},
                ),
                " 단어를 포함하고 있습니다.",
            ],
            style={"fontSize": "18px"},
        ),
    ],
)

if __name__ == "__main__":
    app.run(debug=True)


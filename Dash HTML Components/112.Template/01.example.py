# 이 코드는 Dash의 html.Template가 "화면에 보이지 않는 HTML 조각 상자"라는 점을
# 직접 확인해 보는 가장 단순한 예제입니다.
# 목적: Template 안에 children을 넣어도 브라우저에는 표시되지 않고,
#       일반적인 Dash 앱에서는 거의 필요 없다는 감을 잡는 데 있습니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div(
    style={"padding": "40px"},
    children=[
        html.H3("예제 1: html.Template 기본 동작 확인"),

        html.P(
            "아래에 html.Template 컴포넌트를 넣었지만, "
            "template 안의 내용은 화면에 보이지 않습니다."
        ),

        # 여기서 Template 안에 뭔가를 넣어도
        # <template> 태그 특성 때문에 브라우저는 이 내용을 렌더링하지 않습니다.
        html.Template(
            children=[
                html.Div("이 텍스트는 <template> 안에 있어서 화면에 표시되지 않습니다."),
                html.Div("개발자도구(Elements)에서 <template> 태그를 찾아보면 내용을 확인할 수 있습니다."),
            ],
            id="my-template",
        ),

        html.P(
            "실제로 페이지를 열어보면 위 Template 안의 문장은 보이지 않고, "
            "이 문장만 보일 것입니다."
        ),
    ],
)

if __name__ == "__main__":
    app.run(debug=True)

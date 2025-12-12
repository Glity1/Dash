# Dash에서는 사실상 쓸 일이 거의 없는 특이 케이스

# 이 코드는 Dash에서 html.Title을 사용하면 탭 제목이 바뀌지 않는다는 점을 보여주는 "학습용 예제"입니다.
# 목적: Title 컴포넌트가 <body> 안에 렌더링되기 때문에, 브라우저 탭 제목을 바꾸는 용도로는
#       공식 문서에서도 기대하지 말라고 경고하고 있다는 사실을 직접 확인하도록 돕는 것입니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div(
    style={"padding": "40px"},
    children=[
        html.H3("html.Title 학습용 예제"),
        html.P("아래 html.Title 컴포넌트는 레이아웃 안에 있지만, 브라우저 탭 제목은 바뀌지 않습니다."),
        html.Title("이 텍스트는 <title> 요소의 children이지만, <head>가 아니라 <body> 안에 있습니다."),
        html.P("개발자 도구(Elements)를 보면 <body> 안쪽에 <title> 태그가 생성된 것을 볼 수 있습니다."),
        html.P("탭 제목을 바꾸려면 Dash(__name__, title=...) 옵션을 사용해야 합니다."),
    ],
)

if __name__ == "__main__":
    app.run(debug=True)

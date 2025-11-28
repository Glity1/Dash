# 이 코드는 html.Template 안에 "표의 한 행 모양"을 미리 정의해 두고,
# 화면에는 기본 테이블만 보여주는 예제입니다.
# 목적: Template를 "나중에 쓸 HTML 조각(행 템플릿)"을 저장해 두는 용도로
#       사용할 수 있다는 개념을 이해하는 데 있습니다.
#       (실제 행 추가는 JS 또는 Dash 콜백으로 구현하는 것이 일반적입니다.)

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div(
    style={"padding": "40px"},
    children=[
        html.H3("예제 2: html.Template에 테이블 행 템플릿 저장하기"),

        html.P(
            "아래 표는 실제로 렌더링되는 부분입니다. "
            "그 밑의 html.Template 안에는 '나중에 쓸 수도 있는 행 모양'이 들어있지만, "
            "화면에는 보이지 않습니다."
        ),

        # 실제로 화면에 보이는 테이블
        html.Table(
            style={"borderCollapse": "collapse", "width": "60%"},
            children=[
                html.Thead(
                    html.Tr([
                        html.Th("상품코드"),
                        html.Th("상품명"),
                    ])
                ),
                html.Tbody([
                    html.Tr([
                        html.Td("A001"),
                        html.Td("샘플 상품 1"),
                    ]),
                    html.Tr([
                        html.Td("A002"),
                        html.Td("샘플 상품 2"),
                    ]),
                ])
            ],
        ),

        html.Hr(),

        html.P(
            "아래의 html.Template 안에는 '새로운 행을 만들 때 사용할 기본 모양'이 들어 있습니다. "
            "브라우저 개발자 도구에서 <template id='row-template'>를 찾아보면 구조를 확인할 수 있습니다."
        ),

        # 여기서부터가 Template: "표의 한 행" 모양을 미리 정의해 둠
        html.Template(
            id="row-template",
            children=[
                html.Tr([
                    html.Td("{{code}}", className="record-code"),
                    html.Td("{{name}}", className="record-name"),
                ])
            ]
        ),
    ],
)

if __name__ == "__main__":
    app.run(debug=True)

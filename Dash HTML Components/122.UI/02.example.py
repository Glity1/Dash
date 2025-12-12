# 이 코드는 dcc.Dropdown에서 선택한 카테고리에 따라
# html.Ul의 항목들(Li)을 동적으로 변경하는 예제입니다.
# 목적: Ul의 children을 콜백으로 재생성해서, 데이터에 따라 리스트를 바꾸는
#       기본 패턴을 학습하는 것입니다.

from dash import Dash, html, dcc, Input, Output, callback

app = Dash(__name__)

# 1. 카테고리별 항목 데이터 (실무에선 DB/CSV에서 가져오는 경우가 많음)
CATEGORY_ITEMS = {
    "study": ["Dash 문서 30분 읽기", "Plotly 그래프 한 종류 연습", "오늘 배운 것 요약 정리"],
    "health": ["물 1.5L 마시기", "1만 보 걷기", "스트레칭 10분"],
    "todo": ["이메일 정리하기", "프로젝트 폴더 정리", "내일 할 일 미리 적어두기"],
}

app.layout = html.Div(
    style={"padding": "40px", "fontFamily": "sans-serif"},
    children=[
        html.H3("예제 2: 카테고리별 동적 리스트 (html.Ul + 콜백)"),

        html.P("카테고리를 선택하면 아래 불릿 리스트가 바뀝니다."),

        dcc.Dropdown(
            id="category-dropdown",
            options=[
                {"label": "공부 (Study)", "value": "study"},
                {"label": "건강 (Health)", "value": "health"},
                {"label": "할 일 (General To-Do)", "value": "todo"},
            ],
            value="study",
            clearable=False,
            style={"width": "260px", "marginBottom": "20px"},
        ),

        # 동적으로 내용이 바뀔 Ul
        html.Ul(
            id="dynamic-list",
            style={
                "listStyleType": "square",
                "paddingLeft": "20px",
                "fontSize": "16px",
            },
        ),
    ],
)

# 2. 콜백: 선택된 카테고리에 따라 Ul의 children(html.Li 들)을 만들기
@callback(
    Output("dynamic-list", "children"),
    Input("category-dropdown", "value"),
)
def update_list(category_key):
    items = CATEGORY_ITEMS.get(category_key, [])
    # 각 항목을 Li로 감싸서 리스트로 반환
    return [
        html.Li(text)
        for text in items
    ]

if __name__ == "__main__":
    app.run(debug=True)

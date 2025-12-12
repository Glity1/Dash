# 이 코드는 html.Tr의 n_clicks 속성을 사용해
# "어느 행을 몇 번 클릭했는지"를 보여주는 예제입니다.
# 목적: Tr도 다른 Dash HTML 컴포넌트와 마찬가지로 id, n_clicks를 가질 수 있고,
#       행(row) 단위 인터랙션(클릭 카운트, 선택 등)에 활용할 수 있다는 점을 이해하는 데 있습니다.

from dash import Dash, html, Input, Output, callback

app = Dash(__name__)

# 1. 예제 데이터 (상품명 / 카테고리 / 재고)
items = [
    {"name": "사과",   "category": "과일", "stock": 30},
    {"name": "바나나", "category": "과일", "stock": 12},
    {"name": "우유",   "category": "음료", "stock": 7},
]

def make_clickable_rows(items):
    """각 행(Tr)에 id와 n_clicks를 사용할 수 있도록 준비하는 함수"""
    rows = []
    for i, item in enumerate(items):
        row_id = f"row-{i}"
        rows.append(
            html.Tr(
                id=row_id,
                children=[
                    html.Td(item["name"],     style={"border": "1px solid #ccc", "padding": "4px"}),
                    html.Td(item["category"], style={"border": "1px solid #ccc", "padding": "4px"}),
                    html.Td(item["stock"],    style={"border": "1px solid #ccc", "padding": "4px", "textAlign": "right"}),
                ],
                # 마우스를 올렸을 때 클릭 가능한 느낌을 주기 위한 스타일
                style={
                    "cursor": "pointer",
                },
            )
        )
    return rows

app.layout = html.Div(
    style={"padding": "40px"},
    children=[
        html.H3("예제 2: html.Tr 행 클릭 카운트"),
        html.P("표의 각 행을 클릭해 보세요. 아래에 행별 클릭 횟수가 표시됩니다."),

        html.Table(
            style={"borderCollapse": "collapse", "width": "60%"},
            children=[
                html.Thead(
                    html.Tr([
                        html.Th("상품명",   style={"border": "1px solid #ccc", "padding": "4px"}),
                        html.Th("카테고리", style={"border": "1px solid #ccc", "padding": "4px"}),
                        html.Th("재고",     style={"border": "1px solid #ccc", "padding": "4px"}),
                    ])
                ),
                html.Tbody(
                    make_clickable_rows(items)
                ),
            ],
        ),

        html.Br(),
        html.Div(id="row-click-info"),
    ],
)

# 2. 콜백: 각 행의 n_clicks를 받아서 요약 텍스트 출력
@callback(
    Output("row-click-info", "children"),
    Input("row-0", "n_clicks"),
    Input("row-1", "n_clicks"),
    Input("row-2", "n_clicks"),
)
def show_row_clicks(n0, n1, n2):
    # None(한 번도 안 눌린 상태)을 0으로 처리
    n0 = n0 or 0
    n1 = n1 or 0
    n2 = n2 or 0

    return html.Ul([
        html.Li(f"1행(사과) 클릭 횟수: {n0}"),
        html.Li(f"2행(바나나) 클릭 횟수: {n1}"),
        html.Li(f"3행(우유) 클릭 횟수: {n2}"),
    ])

if __name__ == "__main__":
    app.run(debug=True)

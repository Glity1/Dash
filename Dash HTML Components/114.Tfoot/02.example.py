# 이 코드는 Dropdown 선택에 따라 Tbody의 행과 Tfoot의 합계 행을
# 함께 업데이트하는 예제입니다.
# 목적: Tfoot도 다른 html 컴포넌트와 마찬가지로 id/children을 가지고,
#       콜백에서 동적으로 합계를 다시 계산해 넣을 수 있음을 이해하는 데 있습니다.

from dash import Dash, html, dcc, Input, Output

# 1. 예제 데이터: 카테고리, 상품, 수량, 단가
items = [
    {"category": "과일", "name": "사과",  "qty": 3, "price": 1000},
    {"category": "과일", "name": "바나나", "qty": 2, "price": 1500},
    {"category": "과일", "name": "딸기",  "qty": 5, "price": 800},
    {"category": "음료", "name": "주스",  "qty": 4, "price": 1200},
    {"category": "음료", "name": "탄산수", "qty": 6, "price": 700},
]

def make_body_rows(filtered_items):
    """Tbody에 들어갈 행들(html.Tr 리스트)을 생성하는 함수"""
    rows = []
    for item in filtered_items:
        amount = item["qty"] * item["price"]
        rows.append(
            html.Tr([
                html.Td(item["category"], style={"border": "1px solid #ccc", "padding": "4px"}),
                html.Td(item["name"],     style={"border": "1px solid #ccc", "padding": "4px"}),
                html.Td(item["qty"],      style={"border": "1px solid #ccc", "padding": "4px", "textAlign": "right"}),
                html.Td(item["price"],    style={"border": "1px solid #ccc", "padding": "4px", "textAlign": "right"}),
                html.Td(amount,           style={"border": "1px solid #ccc", "padding": "4px", "textAlign": "right"}),
            ])
        )
    return rows

def make_footer_row(filtered_items):
    """Tfoot에 들어갈 합계 행(html.Tr 하나)을 생성하는 함수"""
    if not filtered_items:
        total_qty = 0
        total_amount = 0
    else:
        total_qty = sum(item["qty"] for item in filtered_items)
        total_amount = sum(item["qty"] * item["price"] for item in filtered_items)

    return html.Tr([
        html.Td("합계", colSpan=2, style={"border": "1px solid #ccc", "padding": "4px", "fontWeight": "bold"}),
        html.Td(total_qty, style={"border": "1px solid #ccc", "padding": "4px", "textAlign": "right", "fontWeight": "bold"}),
        html.Td("",        style={"border": "1px solid #ccc", "padding": "4px"}),
        html.Td(total_amount, style={"border": "1px solid #ccc", "padding": "4px", "textAlign": "right", "fontWeight": "bold"}),
    ])

# 2. Dash 앱 생성
app = Dash(__name__)

# 3. 레이아웃 정의
app.layout = html.Div(
    style={"padding": "40px"},
    children=[
        html.H3("예제 2: Dropdown 필터 + Tfoot 동적 합계"),

        dcc.Dropdown(
            id="category-filter",
            options=[
                {"label": "전체", "value": "all"},
                {"label": "과일만", "value": "과일"},
                {"label": "음료만", "value": "음료"},
            ],
            value="all",
            clearable=False,
            style={"width": "200px", "marginBottom": "20px"},
        ),

        html.Table(
            style={"borderCollapse": "collapse", "width": "70%"},
            children=[
                # 헤더는 고정
                html.Thead(
                    html.Tr([
                        html.Th("카테고리", style={"border": "1px solid #ccc", "padding": "4px"}),
                        html.Th("상품명",   style={"border": "1px solid #ccc", "padding": "4px"}),
                        html.Th("수량",     style={"border": "1px solid #ccc", "padding": "4px"}),
                        html.Th("단가",     style={"border": "1px solid #ccc", "padding": "4px"}),
                        html.Th("금액",     style={"border": "1px solid #ccc", "padding": "4px"}),
                    ])
                ),
                # 이 부분들이 콜백으로 업데이트 됨
                html.Tbody(id="items-tbody"),
                html.Tfoot(id="items-tfoot"),
            ],
        ),
    ],
)

# 4. 콜백: Dropdown 선택에 따라 Tbody와 Tfoot를 함께 갱신
@app.callback(
    Output("items-tbody", "children"),
    Output("items-tfoot", "children"),
    Input("category-filter", "value"),
)
def update_table(category_value):
    # (1) 필터링
    if category_value == "all":
        filtered = items
    else:
        filtered = [item for item in items if item["category"] == category_value]

    # (2) 본문 행과 바닥글 합계를 각각 생성
    body_rows = make_body_rows(filtered)
    footer_row = make_footer_row(filtered)

    # (3) Tbody.children, Tfoot.children으로 반환
    return body_rows, footer_row

if __name__ == "__main__":
    app.run(debug=True)

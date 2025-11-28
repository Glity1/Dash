# 이 코드는 Dash에서 html.Thead / html.Tbody / html.Tfoot을 모두 사용해
# "상품 목록 + 맨 아래 합계 행"이 있는 표를 만드는 예제입니다.
# 목적: Tfoot이 표의 바닥글(합계/요약 영역)이라는 것을,
#       실제 Thead/Tbody/Tfoot 구조와 함께 직관적으로 이해하도록 돕기 위함입니다.

from dash import Dash, html

# 1. 예제 데이터: 상품, 수량, 단가
items = [
    {"name": "사과", "qty": 3, "price": 1000},
    {"name": "바나나", "qty": 2, "price": 1500},
    {"name": "딸기", "qty": 5, "price": 800},
]

# 2. 합계 계산
total_qty = sum(item["qty"] for item in items)
total_amount = sum(item["qty"] * item["price"] for item in items)

# 3. Dash 앱 생성
app = Dash(__name__)

# 4. 레이아웃 정의
app.layout = html.Div(
    style={"padding": "40px"},
    children=[
        html.H3("예제 1: html.Tfoot을 사용한 합계 행 있는 표"),

        html.Table(
            style={
                "borderCollapse": "collapse",
                "width": "60%",
            },
            children=[
                # (1) 헤더 영역: Thead
                html.Thead(
                    html.Tr([
                        html.Th("상품명", style={"border": "1px solid #ccc", "padding": "4px"}),
                        html.Th("수량", style={"border": "1px solid #ccc", "padding": "4px"}),
                        html.Th("단가", style={"border": "1px solid #ccc", "padding": "4px"}),
                        html.Th("금액", style={"border": "1px solid #ccc", "padding": "4px"}),
                    ])
                ),

                # (2) 본문 영역: Tbody
                html.Tbody([
                    html.Tr([
                        html.Td(item["name"],  style={"border": "1px solid #ccc", "padding": "4px"}),
                        html.Td(item["qty"],   style={"border": "1px solid #ccc", "padding": "4px", "textAlign": "right"}),
                        html.Td(item["price"], style={"border": "1px solid #ccc", "padding": "4px", "textAlign": "right"}),
                        html.Td(item["qty"] * item["price"], style={"border": "1px solid #ccc", "padding": "4px", "textAlign": "right"}),
                    ])
                    for item in items
                ]),

                # (3) 바닥글 영역: Tfoot (합계 행)
                html.Tfoot(
                    html.Tr([
                        html.Td("합계", style={"border": "1px solid #ccc", "padding": "4px", "fontWeight": "bold"}),
                        html.Td(total_qty, style={"border": "1px solid #ccc", "padding": "4px", "textAlign": "right", "fontWeight": "bold"}),
                        html.Td("", style={"border": "1px solid #ccc", "padding": "4px"}),  # 단가는 합계가 의미 없으니 비워둠
                        html.Td(total_amount, style={"border": "1px solid #ccc", "padding": "4px", "textAlign": "right", "fontWeight": "bold"}),
                    ])
                ),
            ],
        ),
    ],
)

if __name__ == "__main__":
    app.run(debug=True)

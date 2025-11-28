# 더 이상 정확하지 않거나 관련성이 없는 콘텐츠에 **취소선(Strikethrough)**을 표시하는 데 사용되는 시맨틱 요소입니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H2("html.S 컴포넌트 시연 (부정확하거나 유효하지 않은 정보)"),
    
    html.P("현재 판매되는 상품 목록입니다:"),

    html.Ul([
        html.Li([
            "상품 A: ",
            html.S("₩25,000"),
            " → ",
            html.Strong("₩19,900"), 
            " (할인 판매)"
        ]),
        
        html.Li([
            "상품 B: ",
            html.Strong("₩45,000")
        ]),
        
        html.Li([
            "상품 C의 예상 출시일: ",
            html.S("2025년 3월 1일"),
            " (정정됨: 2025년 5월 15일)"
        ]),
    ])
])

if __name__ == '__main__':
    app.run(debug=True)
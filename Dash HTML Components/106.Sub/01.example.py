# 텍스트 콘텐츠의 **하단에 위치(Subscript)**하는 작은 문자를 정의하는 시맨틱 인라인 요소입니다.
# 주로 수학 공식, 화학 방정식, 또는 날짜 표기법 등 기술적이거나 과학적인 표기에서 사용됩니다.


from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H2("html.Sub 컴포넌트 시연 (아래 첨자)"),
    
    html.Div(
        [
            html.P([
                "화학 공식: ",
                "물은 ",
                html.Strong([
                    "H", 
                    html.Sub("2"), # ⬅️ 아래 첨자
                    "O"
                ]),
                "로 구성됩니다."
            ]),
            
            html.P([
                "수학 공식: ",
                "변수 ",
                html.Strong([
                    "V", 
                    html.Sub("max") # ⬅️ 아래 첨자
                ]),
                "는 최대 속도를 나타냅니다."
            ]),
            
            html.P([
                "날짜 표기: ",
                "2025년 11월 28",
                html.Sub("th") # ⬅️ 아래 첨자
            ])
        ],
        style={'padding': '15px', 'border': '1px dashed #3498db'}
    )
])

if __name__ == '__main__':
    app.run(debug=True)
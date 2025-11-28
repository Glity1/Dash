from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H2("html.Rb 컴포넌트 시연 (Ruby Base)"),
    html.P("루비 주석은 주로 동아시아 언어의 발음(후리가나 등)을 표시할 때 사용됩니다."),

    html.Div([
        html.P([
            "일본어로 '도쿄'는 ",
            
            # 🌟 html.Ruby 컨테이너 🌟
            html.Ruby(
                [
                    # 1. html.Rb: 주석이 달릴 기본 텍스트 (Base Text)
                    html.Rb("東京"), 
                    
                    # 2. html.Rt: 기본 텍스트 위에 표시될 주석 텍스트 (Ruby Text, 후리가나)
                    html.Rt("とうきょう"),
                    
                    # html.Rp: 루비 주석을 지원하지 않는 브라우저를 위한 괄호 (생략 가능)
                    # html.Rp("("),
                    # html.Rp(")"),
                ],
                style={'fontSize': '1.5em', 'marginRight': '20px'}
            ),
            "라고 씁니다."
        ]),

        html.P([
            "한국어로 '금'을 뜻하는 한자는 ",
            
            # 🌟 다른 예시 🌟
            html.Ruby(
                [
                    html.Rb("金"),
                    html.Rt("금")
                ],
                style={'fontSize': '1.5em'}
            ),
            "입니다."
        ])
    ])
])

if __name__ == '__main__':
    app.run(debug=True)
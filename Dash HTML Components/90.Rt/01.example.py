# 루비 주석(Ruby Annotation)에서 기본 텍스트(html.Rb) 위에 표시되는 주석 텍스트, 즉 발음 기호나 해설을 정의하는 데 사용됩니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H2("html.Rt 컴포넌트 시연 (발음 주석)"),
    html.P("html.Rt는 기본 텍스트 위에 작은 글씨로 표시됩니다."),

    html.Div([
        html.P([
            "산(山)을 일본어로 읽는 방법: ",
            
            # 🌟 html.Ruby 컨테이너 🌟
            html.Ruby(
                [
                    # 1. html.Rb: 기본 텍스트 (Base Text)
                    html.Rb("山"), 
                    
                    # 2. html.Rp: 구형 브라우저를 위한 괄호 폴백
                    html.Rp("("),
                    
                    # 3. html.Rt: 주석 텍스트 (Ruby Text, 발음)
                    html.Rt("やま"), 
                    
                    # 4. html.Rp: 닫는 괄호 폴백
                    html.Rp(")")
                ],
                style={'fontSize': '2em', 'marginRight': '20px'}
            ),
            " (야마) 입니다."
        ]),

        html.P([
            "중국어 병음 주석 예시: ",
            html.Ruby(
                [
                    html.Rb("你好"),
                    html.Rt("nǐ hǎo")
                ],
                style={'fontSize': '1.5em'}
            ),
            " (안녕하세요)."
        ])
    ])
])

if __name__ == '__main__':
    app.run(debug=True)
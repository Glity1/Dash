# 동아시아 언어(주로 일본어, 중국어)에서 사용되는 **루비 주석(Ruby Annotation)**의 주요 컨테이너입니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H2("html.Ruby 컴포넌트 시연 (완전한 루비 주석 구조)"),
    html.P("Ruby 태그는 기본 텍스트와 주석 텍스트를 하나의 단위로 묶어줍니다."),

    # 🌟 html.Ruby 컨테이너 🌟
    html.Ruby(
        [
            # 1. 기본 텍스트 (Base Text)
            html.Rb("東京"), 
            
            # 2. 폴백 괄호 시작 (미지원 브라우저용)
            html.Rp("("),
            
            # 3. 주석 텍스트 (Ruby Text: 발음)
            html.Rt("とうきょう"), 
            
            # 4. 폴백 괄호 끝
            html.Rp(")")
        ],
        style={'fontSize': '3em', 'margin': '20px', 'lineHeight': '1.5'}
    ),
    
    html.P([
        "이 구조는 ",
        html.Code("html.Rb"), 
        ", ", 
        html.Code("html.Rt"), 
        ", 그리고 ", 
        html.Code("html.Rp"),
        "를 모두 사용하여 호환성을 높였습니다."
    ])
])

if __name__ == '__main__':
    app.run(debug=True)
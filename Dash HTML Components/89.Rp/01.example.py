# **루비 주석(Ruby Annotation)**을 지원하지 않는 구형 또는 일부 브라우저에서 
# 주석 텍스트(html.Rt)를 괄호나 기타 문자로 감싸서 표시해주기 위해 사용되는 폴백(Fallback) 요소입니다.
# 폴백 요소(Fallback Element)란 웹 개발에서 특정 기능, 태그, 또는 기술을 브라우저가 지원하지 않을 때를 대비하여, 대신 표시하거나 실행되도록 준비해 둔 대체 요소

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H2("html.Rp 컴포넌트 시연 (Ruby 괄호)"),
    html.P("html.Rp의 내용은 루비 주석을 지원하지 않는 브라우저에서만 나타납니다."),

    html.Div([
        html.P([
            "일본어 단어: ",
            
            # 🌟 html.Ruby 컨테이너 🌟
            html.Ruby(
                [
                    # 1. html.Rb: 기본 텍스트 (Base Text)
                    html.Rb("漢字"), 
                    
                    # 2. html.Rp: 루비 미지원 시 주석 앞에 표시할 괄호
                    html.Rp("("),
                    
                    # 3. html.Rt: 주석 텍스트 (Ruby Text, 발음)
                    html.Rt("かんじ"),
                    
                    # 4. html.Rp: 루비 미지원 시 주석 뒤에 표시할 괄호
                    html.Rp(")")
                ],
                style={'fontSize': '1.5em', 'marginRight': '20px'}
            ),
            "를 읽는 방법입니다."
        ])
    ])
])

if __name__ == '__main__':
    app.run(debug=True)
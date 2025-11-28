# 일반적으로 브라우저 기본 스타일에서 텍스트 크기를 증가시킵니다.
# HTML5 표준에서 더 이상 사용되지 않는(obsolete) 요소로 분류

import dash
from dash import html

app = dash.Dash(__name__)

app.layout = html.Div(
    style={'maxWidth': '600px', 'margin': '50px auto'},
    children=[
        html.H3("html.Big 컴포넌트 예제"),
        
        html.P(
            [
                "이것은 일반적인 텍스트입니다. 그리고 여기에 ",
                
                # 1. html.Big 컴포넌트 사용 (구식 방법)
                html.Big(
                    "Big 컴포넌트를 사용하여 텍스트를 크게 만듭니다.",
                    style={'color': 'red'}  # Big 태그 자체는 스타일링 가능
                ),
                
                " (참고: 이 방법은 더 이상 권장되지 않습니다.)"
            ]
        ),
        
        html.P(
            [
                "웹 표준을 따르는 방법은 다음과 같습니다: ",
                
                # 2. CSS(style 속성)를 사용하여 텍스트 크기 조절 (권장 방법)
                html.Span(
                    "CSS를 사용하여 텍스트를 크게 만듭니다.",
                    style={'fontSize': '1.4em', 'fontWeight': 'bold', 'color': 'blue'}
                ),
                
                " 이 방법이 훨씬 유연하고 현대적입니다."
            ]
        )
    ]
)

if __name__ == '__main__':
    app.run_server(debug=True)
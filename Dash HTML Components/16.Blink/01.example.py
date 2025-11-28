# 내부에 포함된 텍스트를 깜빡거리게(Blink) 표시하는 데 사용되었습니다. 이는 사용자에게 특정 텍스트를 강조하거나 주목시키기 위한 시각적 효과였습니다.
# 태그는 HTML 표준에서 더 이상 사용되지 않는(obsolete) 요소이며, 어떤 최신 브라우저에서도 지원되지 않습니다.

import dash
from dash import html

app = dash.Dash(__name__)

# CSS 애니메이션 스타일 정의 (Blink 효과를 대체하는 현대적 방법)
# 이 스타일을 사용하여 깜빡이는 효과를 구현합니다.
app.index_string = '''
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>{%title%}</title>
        {%favicon%}
        {%css%}
        <style>
            @keyframes blink-animation {
                0%, 100% { opacity: 1; }
                50% { opacity: 0; }
            }
            .blinking-text {
                animation: blink-animation 1s steps(1, start) infinite;
            }
        </style>
    </head>
    <body>
        {%app_entry%}
        <footer>
            {%config%}
            {%scripts%}
            {%renderer%}
        </footer>
    </body>
</html>
'''

app.layout = html.Div(
    style={'maxWidth': '600px', 'margin': '50px auto'},
    children=[
        html.H3("html.Blink 컴포넌트 및 CSS 대안 예제"),
        
        # 1. html.Blink 컴포넌트 사용 (구식 방법 - 효과 없음)
        html.P(
            [
                "이 텍스트는 ",
                html.Blink(
                    "Blink 컴포넌트로 감싸져 있습니다.",
                    style={'color': 'red'} 
                ),
                " (참고: 최신 브라우저에서는 깜빡이지 않습니다.)"
            ]
        ),
        
        # 2. CSS 애니메이션을 사용하여 깜빡이는 효과 구현 (권장 방법)
        html.P(
            [
                "이 텍스트는 ",
                html.Span(
                    "CSS 애니메이션을 사용하여 깜빡입니다.",
                    className='blinking-text', # 위에서 정의한 CSS 클래스 적용
                    style={'color': 'green', 'fontWeight': 'bold'}
                ),
                " (웹 표준을 따르는 현대적 방법입니다.)"
            ]
        )
    ]
)

if __name__ == '__main__':
    # 웹 접근성 문제로 인해 Blink 효과는 피하고, 긴급 상황 시에만 CSS 대안을 사용하세요.
    app.run(debug=True)
# HTML5에서 사용이 권장되지 않는(Deprecated) 요소이며, 웹 표준에서는 텍스트 스타일링에 CSS를 사용하도록 권장

import dash
from dash import html, dcc

# 1. Dash 앱 초기화
app = dash.Dash(__name__)

# 2. 레이아웃 정의
app.layout = html.Div([
    html.H1("html.Font 컴포넌트 사용 예시"),
    
    html.H2("1. html.Font 사용 (권장되지 않음)"),
    # html.Font 컴포넌트 사용. 실제 렌더링은 해당 HTML 태그의 지원 여부에 따라 달라질 수 있습니다.
    # 참고: Dash의 html.Font 래퍼는 'color', 'size'와 같은 속성을 직접 지원하지 않을 수 있으며,
    # 'style' 속성을 사용하는 것이 일반적입니다.
    html.Div([
        html.Font(
            # children 속성에 텍스트 포함
            '이 텍스트는 html.Font 컴포넌트를 사용하여 스타일을 적용했습니다.',
            style={
                # style 딕셔너리를 사용하여 색상, 크기 지정
                'color': 'red', 
                'fontSize': '20px',
                'fontFamily': 'Arial, sans-serif'
            }
        ),
    ]),
    
    html.Hr(), # 수평선
    
    html.H2("2. html.Div 또는 html.Span 사용 (권장되는 방법)"),
    # 표준 HTML 컴포넌트(Div 또는 Span)와 style 속성을 사용하여 동일한 결과를 얻는 것이 권장됩니다.
    html.Div(
        '이 텍스트는 html.Div와 style 속성을 사용하여 스타일을 적용했습니다.',
        style={
            'color': 'red',
            'fontSize': '20px', 
            'fontFamily': 'Arial, sans-serif',
            'fontWeight': 'bold' # 추가 스타일링 가능
        }
    )
])

# 3. 앱 실행
if __name__ == '__main__':
    # 디버그 모드로 앱을 실행합니다.
    app.run_server(debug=True)
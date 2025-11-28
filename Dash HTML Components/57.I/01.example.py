# 전통적으로 이탤릭체(기울임꼴) 텍스트를 표현하는 데 사용

from dash import Dash, html
# 실제 아이콘을 표시하려면 외부 CSS나 라이브러리(예: FontAwesome, Bootstrap Icons)가 필요합니다.

app = Dash(__name__)

app.layout = html.Div([

    html.H3("1. 시맨틱 텍스트 강조"),

    html.P([
        "이 문장의 일부 단어는 ",
        # 🌟 html.I 사용 예시 1: 시맨틱 강조 (이탤릭체) 🌟
        html.I("외국어(e.g., C'est la vie)"),
        "를 나타내기 위해 사용되었습니다."
    ]),
    
    html.Hr(),
    
    html.H3("2. 아이콘 컨테이너로 활용 (FontAwesome 가정)"),
    
    html.Div([
        # 🌟 html.I 사용 예시 2: 아이콘 표시 🌟
        # FontAwesome과 같은 라이브러리의 클래스를 사용하여 아이콘을 렌더링합니다.
        html.I(
            className="fa fa-info-circle",  # FontAwesome 아이콘 클래스 (가정)
            style={'fontSize': '24px', 'color': '#2980B9', 'marginRight': '10px'}
        ),
        html.Span("정보 알림 아이콘")
    ], style={'display': 'flex', 'alignItems': 'center'}),

    html.Div([
        # 🌟 html.I 사용 예시 3: 다른 아이콘 🌟
        html.I(
            className="fa fa-chart-line", 
            style={'fontSize': '24px', 'color': '#27AE60', 'marginRight': '10px'}
        ),
        html.Span("실적 그래프 아이콘")
    ], style={'display': 'flex', 'alignItems': 'center', 'marginTop': '10px'})
])

if __name__ == '__main__':
    app.run(debug=True)
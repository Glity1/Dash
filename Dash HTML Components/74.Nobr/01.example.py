# 컴포넌트를 사용하여 텍스트의 줄 바꿈을 막는 방법

from dash import Dash, html

app = Dash(__name__)

# CSS 대안
CSS_NOWRAP_STYLE = {'whiteSpace': 'nowrap', 'backgroundColor': '#f0f8ff', 'padding': '5px'}

app.layout = html.Div([

    html.H2("⚠️ html.Nobr 컴포넌트 시연 (비표준/폐지됨)"),
    html.P("브라우저 창의 크기를 줄여보세요. 아래 두 텍스트는 줄 바꿈이 발생하지 않습니다."),
    
    html.Hr(),

    # 🌟 1. html.Nobr 사용 예시 🌟
    html.Div([
        html.Label("html.Nobr 사용: "),
        html.Nobr(
            "이 텍스트는 매우 매우 길고, 아무리 창을 줄여도 강제로 한 줄로 유지될 것입니다. 스크롤바가 생길 수 있습니다.",
            id="nobr-example"
        )
    ], style={'marginBottom': '20px'}),
    
    html.Hr(),

    # 🌟 2. 권장 대안: CSS 사용 예시 🌟
    html.Div([
        html.Label("CSS (white-space: nowrap) 사용: "),
        html.Span(
            "이 텍스트 역시 CSS 속성 덕분에 한 줄로 유지될 것입니다. 이것이 표준적인 방법입니다.",
            style=CSS_NOWRAP_STYLE,
            id="css-nowrap-example"
        )
    ])
])

if __name__ == '__main__':
    app.run(debug=True)
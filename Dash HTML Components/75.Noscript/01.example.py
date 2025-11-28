# 컴포넌트를 사용하여 자바스크립트가 비활성화된 사용자에게 경고 메시지를 표시하는 방법

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    # 🌟 html.Noscript 컴포넌트 사용 예시 🌟
    html.Noscript(
        [
            html.Div(
                [
                    html.H3("🚨 경고: JavaScript가 비활성화되었습니다.", style={'color': 'white'}),
                    html.P(
                        "이 대시보드는 JavaScript에 의존하여 작동합니다. "
                        "모든 기능을 사용하려면 브라우저 설정을 확인하고 JavaScript를 활성화해 주세요.",
                        style={'color': 'white'}
                    )
                ],
                style={
                    'backgroundColor': '#C0392B', # 강한 경고색
                    'padding': '20px',
                    'borderRadius': '5px',
                    'textAlign': 'center',
                    'border': '3px solid #E74C3C'
                }
            )
        ]
    ),
    
    html.Hr(),
    
    html.H2("대시보드 주요 콘텐츠"),
    html.P("JavaScript가 활성화된 경우 이 콘텐츠가 정상적으로 보입니다."),
    
    # 일반적인 Dash 콘텐츠 (JavaScript 필요)
    html.Div(id='main-app-content', children="동적인 데이터 시각화 영역")
])

if __name__ == '__main__':
    app.run(debug=True)
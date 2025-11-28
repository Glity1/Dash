# 태그 안에 포함된 모든 콘텐츠(텍스트, 이미지, 다른 컴포넌트 등)를 해당 블록 요소 내에서 **가운데 정렬(수평 중앙)**합니다.

import dash
from dash import html, dcc

app = dash.Dash(__name__)

app.layout = html.Div(
    style={'maxWidth': '800px', 'margin': '50px auto'},
    children=[
        html.H3("html.Center 컴포넌트 예제 및 CSS 비교"),
        
        # --- 1. html.Center 사용 (권장하지 않음) ---
        html.Div([
            html.H4("1. html.Center 사용 (비권장)"),
            html.Center([
                html.P("이 텍스트는 Center 태그에 의해 중앙 정렬됩니다."),
                dcc.Graph(
                    figure={
                        'data': [{'y': [1, 3, 2]}],
                        'layout': {'height': 200, 'width': 300}
                    },
                    style={'border': '1px solid #ccc'}
                )
            ], style={'border': '2px solid red', 'padding': '10px', 'marginBottom': '20px'})
        ]),
        
        html.Hr(), # 수평선
        
        # --- 2. CSS 스타일 사용 (권장되는 방법) ---
        html.Div([
            html.H4("2. CSS를 사용한 중앙 정렬 (권장)"),
            
            # 텍스트 중앙 정렬: 부모 요소에 'textAlign: "center"' 적용
            html.Div(
                "이 텍스트는 CSS 'textAlign' 속성으로 중앙 정렬됩니다.",
                style={
                    'textAlign': 'center', 
                    'border': '2px solid green', 
                    'padding': '10px',
                    'marginBottom': '10px'
                }
            ),
            
            # 블록 요소(Graph) 중앙 정렬: 'margin: "0 auto"' 적용
            dcc.Graph(
                figure={
                    'data': [{'y': [2, 1, 3]}],
                    'layout': {'height': 200, 'width': 300}
                },
                style={
                    'border': '1px solid #ccc',
                    'margin': '0 auto'  # 블록 요소 중앙 정렬을 위한 표준 CSS
                }
            )
        ])
    ]
)

if __name__ == '__main__':
    app.run_server(debug=True)
from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([
    
    html.H2("주요 단축키 안내"),

    # 🌟 html.Kbd 사용 예시 1: 텍스트 포맷팅 🌟
    html.Div([
        html.P("문서를 저장하려면 다음 키를 누르세요: "),
        html.P([
            html.Kbd("Ctrl", style={'marginRight': '5px'}),
            html.Span(" + "),
            html.Kbd("S")
        ], style={'fontSize': '1.1em', 'fontWeight': 'bold', 'color': '#333'}) # 전체 단축키 그룹 스타일
    ]),
    
    html.Hr(),
    
    # 🌟 html.Kbd 사용 예시 2: 메뉴 탐색 🌟
    html.Div([
        html.P("메뉴를 열려면: "),
        html.Kbd("Alt"),
        html.Span(" + "),
        html.Kbd("F")
    ]),
    
    html.Hr(),
    
    # 🌟 html.Kbd 사용 예시 3: 함수 입력 🌟
    html.Div([
        html.P("명령줄에서 파일을 삭제하려면: "),
        html.Kbd("rm -rf file.txt")
    ], style={'backgroundColor': '#f0f0f0', 'padding': '10px', 'borderRadius': '5px'})
])

if __name__ == '__main__':
    app.run(debug=True)
# 텍스트나 문장 내의 일부분을 그룹화하거나 인라인 수준의 스타일링을 적용하기 위해 사용되는 가장 일반적인 인라인(Inline) 컨테이너입니다.

from dash import Dash, html, dcc, Input, Output

app = Dash(__name__)

app.layout = html.Div([

    html.H2("html.Span 컴포넌트 시연 (인라인 스타일링 및 콜백)"),
    
    html.P([
        "현재 Dash 앱의 상태는 ",
        # 🌟 html.Span을 사용하여 콜백의 타겟 및 스타일 지정 🌟
        html.Span(
            "초기화됨", 
            id='status-span', 
            style={'fontWeight': 'bold', 'color': 'gray', 'padding': '3px 5px', 'border': '1px solid gray'}
        ),
        "입니다. 아래 버튼을 클릭하여 상태를 변경하세요."
    ]),
    
    html.Button("상태 업데이트", id='update-button', n_clicks=0, style={'marginTop': '15px'}),
    
    html.Hr(),
    
    html.P([
        "인라인 스타일링 예시: ",
        # 🌟 인라인 스타일링 목적의 Span 🌟
        html.Span(
            "이 단어는 중요합니다.", 
            style={'color': '#e74c3c', 'backgroundColor': '#f9f9f9', 'borderBottom': '2px dashed #e74c3c'}
        ),
        " 그리고 이 텍스트는 일반 텍스트입니다."
    ])
])

# 콜백: 버튼 클릭 시 Span의 내용을 업데이트하고 스타일을 변경
@app.callback(
    Output('status-span', 'children'),
    Output('status-span', 'style'),
    [Input('update-button', 'n_clicks')]
)
def update_status(n_clicks):
    # n_clicks는 0부터 시작하므로, 첫 번째 클릭 시 1이 됩니다.
    if n_clicks == 0:
        new_text = "준비됨"
        new_style = {'fontWeight': 'bold', 'color': 'gray', 'padding': '3px 5px', 'border': '1px solid gray'}
    elif n_clicks % 2 == 1:
        new_text = "활성 상태"
        new_style = {'fontWeight': 'bold', 'color': 'white', 'backgroundColor': '#2ecc71', 'border': '1px solid #27ae60', 'borderRadius': '4px'}
    else:
        new_text = "대기 중"
        new_style = {'fontWeight': 'bold', 'color': '#3498db', 'backgroundColor': '#ecf0f1', 'border': '1px solid #3498db', 'borderRadius': '4px'}

    return new_text, new_style


if __name__ == '__main__':
    app.run(debug=True)
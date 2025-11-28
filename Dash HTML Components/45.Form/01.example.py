# <form>은 action 속성에 지정된 URL로 method (GET 또는 POST)에 따라 데이터를 전송하는 역할을 합니다

import dash
from dash import html
from dash import dcc
from dash.dependencies import Input, Output, State

# 1. Dash 앱 초기화
app = dash.Dash(__name__)

# 2. 레이아웃 정의
app.layout = html.Div([
    html.H1("html.Form을 사용한 사용자 입력"),
    
    # --- html.Form 컴포넌트 시작 ---
    html.Form(
        id='user-input-form',
        # Dash에서는 action과 method 속성을 필수로 사용하지 않습니다.
        # 콜백을 통해 데이터 처리 및 전달을 제어합니다.
        style={
            'border': '1px solid #ddd', 
            'padding': '20px', 
            'borderRadius': '5px',
            'maxWidth': '400px',
            'margin': '20px auto'
        },
        children=[
            # 사용자 이름 입력
            html.Div([
                html.Label('이름:', style={'display': 'block', 'marginBottom': '5px'}),
                dcc.Input(id='name-input', type='text', placeholder='이름을 입력하세요', 
                          style={'width': '100%', 'padding': '8px', 'marginBottom': '15px'})
            ]),
            
            # 비밀번호 입력
            html.Div([
                html.Label('비밀번호:', style={'display': 'block', 'marginBottom': '5px'}),
                dcc.Input(id='password-input', type='password', placeholder='비밀번호를 입력하세요', 
                          style={'width': '100%', 'padding': '8px', 'marginBottom': '20px'})
            ]),
            
            # 제출 버튼 (Form 내부에 버튼이 있으면 Enter 키로 제출 가능)
            html.Button('정보 제출', id='submit-button', n_clicks=0, 
                        style={'backgroundColor': '#007bff', 'color': 'white', 'padding': '10px 15px', 'border': 'none', 'borderRadius': '5px'})
        ]
    ),
    # --- html.Form 컴포넌트 끝 ---
    
    html.Div(id='output-message', style={'marginTop': '20px', 'textAlign': 'center'})
])

# 3. 콜백 정의
# 버튼 클릭 또는 폼 내부의 Enter 키 입력을 감지하여 데이터를 처리합니다.
@app.callback(
    Output('output-message', 'children'),
    [Input('submit-button', 'n_clicks')],
    [State('name-input', 'value'),
     State('password-input', 'value')]
)
def update_output(n_clicks, name, password):
    if n_clicks > 0:
        # 비밀번호는 보안상 표시하지 않습니다.
        return html.P(f"제출 완료! 사용자 이름: {name}. (비밀번호는 안전하게 처리되었습니다.)")
    return html.P("위 양식에 정보를 입력하고 '정보 제출' 버튼을 클릭하세요.")


# 4. 앱 실행
if __name__ == '__main__':
    app.run(debug=True)
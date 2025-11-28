from dash import Dash, html, dcc

app = Dash(__name__)

# 입력 필드에 사용할 고유 ID를 정의합니다.
INPUT_ID = "username-input"

app.layout = html.Div([

    html.H2("html.Label 컴포넌트 시연"),

    # 1. 🌟 html.Label 사용 예시 🌟
    html.Label(
        # children: 레이블로 표시될 텍스트
        children="사용자 이름 입력:", 
        
        # htmlFor: 연결할 폼 요소의 ID를 지정합니다. 
        # 이 값이 dcc.Input의 id와 같아야 합니다.
        htmlFor=INPUT_ID,
        
        style={'display': 'block', 'marginBottom': '5px', 'fontWeight': 'bold'}
    ),
    
    # 2. 연결될 폼 요소 (dcc.Input)
    dcc.Input(
        id=INPUT_ID, # Label의 htmlFor와 동일해야 함!
        type='text', 
        placeholder="이름을 입력하세요.",
        style={'width': '300px', 'padding': '8px'}
    ),
    
    html.Hr(style={'marginTop': '30px'}),

    html.P("👆 위 '사용자 이름 입력' 텍스트를 클릭해 보세요. 입력 필드에 포커스가 이동합니다.")
])

if __name__ == '__main__':
    app.run(debug=True)
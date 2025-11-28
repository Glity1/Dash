# 이 컴포넌트는 사용자가 폼을 제출할 때, 개인 키는 로컬에 저장하고 공개 키는 서버로 전송하여 사용자를 인증하는 목적으로 설계되었습니다. 
# 이는 주로 클라이언트 인증서 기반의 보안 시스템을 구축할 때 사용

from dash import Dash, html, Input, dcc

app = Dash(__name__)

app.layout = html.Div([

    html.H2("⚠️ html.Keygen 컴포넌트 시연 (폐지됨)", style={'color': '#E74C3C'}),
    html.P("이 컴포넌트는 현대 웹 브라우저에서 지원되지 않습니다. 기능하지 않습니다."),

    
    html.Form([
        html.Label("사용자 이름: "),
        
        # 🌟 html.Input 대신 dcc.Input 사용 🌟
        dcc.Input(
            type='text', 
            name='username', 
            value='기본값' # dcc.Input은 'value'를 사용합니다.
        ),
        html.Br(),
        
        # 🌟 html.Keygen 사용 예시 🌟
        # 이 컴포넌트는 브라우저에 따라 완전히 무시되거나 빈 공간으로 렌더링됩니다.
        html.Keygen(
            id="deprecated-keygen"
        ),
        html.Br(),
        
        html.Button("폼 제출", type='submit')
    ], action="/submit-form", method="POST")

])

if __name__ == '__main__':
    app.run(debug=True)
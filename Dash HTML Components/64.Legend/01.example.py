# 웹 페이지에서 메뉴 항목, 할 일 목록, 단계별 지침, 데이터 목록 등 구조화된 항목을 나열할 때 필수적입니다.

from dash import Dash, html, dcc

app = Dash(__name__)

app.layout = html.Div([

    html.H2("html.Legend 컴포넌트 시연"),

    # 🌟 html.Fieldset과 html.Legend를 사용하여 폼 요소 그룹화 🌟
    html.Fieldset(
        style={'padding': '15px', 'border': '1px solid #ccc', 'borderRadius': '5px'},
        
        children=[
            # 1. html.Legend: Fieldset의 제목을 정의합니다. (반드시 첫 번째 자식이어야 함)
            html.Legend(
                "사용자 연락처 정보", 
                style={'fontWeight': 'bold', 'color': '#3498DB', 'padding': '0 10px'}
            ),
            
            # 2. 그룹에 속하는 첫 번째 폼 요소
            html.Label('이메일 주소:', htmlFor='email-input'),
            dcc.Input(id='email-input', type='email', placeholder='name@example.com'),
            
            html.Br(),
            
            # 3. 그룹에 속하는 두 번째 폼 요소
            html.Label('전화번호:', htmlFor='phone-input'),
            dcc.Input(id='phone-input', type='tel', placeholder='010-0000-0000'),
            
            html.Br(),
        ]
    ),
    
    html.Br(),
    
    html.Button('정보 제출', id='submit-btn')
])

if __name__ == '__main__':
    app.run(debug=True)
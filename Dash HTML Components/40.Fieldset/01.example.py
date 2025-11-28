# 웹 양식(Form) 내에서 관련된 요소들을 그룹화하는 데 사용

import dash
from dash import html, dcc

app = dash.Dash(__name__)

# 공통 스타일
input_style = {'marginBottom': '10px'}
label_style = {'display': 'block', 'fontWeight': 'bold'}
fieldset_style = {'marginBottom': '20px', 'padding': '15px', 'border': '1px solid #ccc', 'borderRadius': '5px'}


app.layout = html.Div(
    style={'maxWidth': '500px', 'margin': '50px auto', 'padding': '20px', 'border': '1px solid #eee'},
    children=[
        html.H3("html.Fieldset 컴포넌트 예제 (양식 그룹화)"),
        
        # 1. 개인 정보 그룹 Fieldset
        html.Fieldset(
            style=fieldset_style,
            children=[
                # Legend: Fieldset의 제목
                html.Legend(
                    "개인 정보", 
                    style={'fontWeight': 'bold', 'color': '#007bff', 'padding': '0 10px'}
                ),
                
                # 이름 입력 필드
                html.Label("이름:", style=label_style),
                dcc.Input(
                    id='input-name',
                    type='text',
                    placeholder='이름을 입력하세요',
                    style=input_style
                ),

                # 이메일 입력 필드
                html.Label("이메일:", style=label_style),
                dcc.Input(
                    id='input-email',
                    type='email',
                    placeholder='이메일을 입력하세요',
                    style=input_style
                ),
            ]
        ),
        
        # 2. 설정 옵션 그룹 Fieldset (비활성화 예시)
        html.Fieldset(
            # disabled=True를 추가하여 이 그룹의 모든 컨트롤을 비활성화합니다.
            disabled=True, 
            style=fieldset_style,
            children=[
                html.Legend(
                    "알림 설정 (현재 비활성화됨)", 
                    style={'fontWeight': 'bold', 'color': '#dc3545', 'padding': '0 10px'}
                ),
                
                # 체크박스
                dcc.Checklist(
                    options=[
                        {'label': ' 뉴스레터 구독', 'value': 'news'},
                        {'label': ' 특별 할인 알림 수신', 'value': 'promo'}
                    ],
                    value=['news'],
                    id='checklist-options',
                    style=input_style
                ),
            ]
        ),
        
        html.Button('제출', id='submit-button', n_clicks=0)
    ]
)

if __name__ == '__main__':
    app.run(debug=True)
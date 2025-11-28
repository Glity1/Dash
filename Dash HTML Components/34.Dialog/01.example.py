# 웹 애플리케이션에서 모달(Modal) 대화 상자나 팝업 창을 만드는 데 사용

import dash
from dash import html, callback, Input, Output, State


app = dash.Dash(__name__)

dialog_style = {
    'border': '1px solid #ccc',
    'padding': '20px',
    'backgroundColor': 'white',
    'borderRadius': '8px',
    'boxShadow': '0 4px 12px rgba(0, 0, 0, 0.2)',
    'width': '400px',
    'position': 'fixed', # 화면 중앙에 고정
    'top': '50%',
    'left': '50%',
    'transform': 'translate(-50%, -50%)',
    'zIndex': 1000 # 다른 요소 위에 표시
}


app.layout = html.Div(
    style={'padding': '20px'},
    children=[
        html.H3("html.Dialog 컴포넌트 예제 (팝업/모달)"),
        
        # 팝업을 여는 버튼
        html.Button(
            '팝업 열기', 
            id='open-dialog-button', 
            n_clicks=0
        ),
        
        # 팝업 메시지를 표시할 영역
        html.Div(id='dialog-status', style={'marginTop': '10px'}),
        
        # 1. Dialog 컴포넌트 (기본적으로 숨겨짐)
        html.Dialog(
            id='my-dialog',
            # 'open=True'가 아니므로 초기에는 숨겨집니다.
            style=dialog_style,
            children=[
                html.H4("경고: 중요한 알림입니다!"),
                html.P("계속하려면 아래 버튼을 클릭하여 동의해야 합니다."),
                html.Button(
                    '닫기 및 확인', 
                    id='close-dialog-button',
                    n_clicks=0,
                    style={'backgroundColor': '#007bff', 'color': 'white', 'border': 'none', 'padding': '10px 15px', 'borderRadius': '5px', 'cursor': 'pointer'}
                )
            ]
        )
    ]
)

# 콜백: 버튼 클릭에 따라 Dialog의 open 상태를 토글합니다.
@callback(
    Output('my-dialog', 'open'),
    Output('dialog-status', 'children'),
    Input('open-dialog-button', 'n_clicks'),
    Input('close-dialog-button', 'n_clicks'),
    State('my-dialog', 'open'),
    prevent_initial_call=True
)
def toggle_dialog(open_clicks, close_clicks, is_open):
    # 어떤 버튼이 클릭되었는지 확인 (가장 최근에 클릭된 버튼)
    ctx = dash.callback_context
    if not ctx.triggered:
        raise dash.exceptions.PreventUpdate

    button_id = ctx.triggered[0]['prop_id'].split('.')[0]
    
    status_message = ''
    new_open_state = is_open

    if button_id == 'open-dialog-button':
        new_open_state = True
        status_message = '팝업이 열렸습니다.'
    elif button_id == 'close-dialog-button':
        new_open_state = False
        status_message = '팝업이 닫혔습니다.'
    
    return new_open_state, status_message


if __name__ == '__main__':
    app.run(debug=True)
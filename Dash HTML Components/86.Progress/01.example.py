# 역할: 사용자에게 **작업의 진행 상태(Completion Progress)**를 시각적으로 표시하는 데 사용되는 시맨틱(Semantic) 요소입니다.

from dash import Dash, html, dcc, Input, Output
import time # 시뮬레이션을 위한 time 모듈

app = Dash(__name__)

MAX_VALUE = 100

app.layout = html.Div([

    html.H2("html.Progress 컴포넌트 시연 (작업 진행률)"),
    
    html.Label("작업 시작:"),
    dcc.Interval(
        id='interval-component',
        interval=1*100, # 1초마다 인터벌 발생
        n_intervals=0,
        max_intervals=MAX_VALUE # 100초 후 중지
    ),

    # 🌟 html.Progress 사용 예시 🌟
    html.Progress(
        id='progress-bar',
        value='0',          # 초기값 0
        max=MAX_VALUE,    # 최대값 100
        style={'width': '80%', 'height': '30px', 'marginTop': '10px'}
    ),
    
    html.Div(id='progress-output', style={'marginTop': '10px'})
])


# 🎯 콜백: 인터벌에 따라 진행률 업데이트
@app.callback(
    [Output('progress-bar', 'value'),
     Output('progress-output', 'children')],
    [Input('interval-component', 'n_intervals')]
)
def update_progress(n_intervals):
    # n_intervals는 1초마다 1씩 증가합니다.
    current_value = n_intervals
    
    if current_value > MAX_VALUE:
        # 최대값에 도달하면 멈춥니다.
        current_value = MAX_VALUE
        status_text = "✨ 작업 완료!"
    elif current_value == 0:
        status_text = "작업 대기 중..."
    else:
        status_text = f"현재 진행률: {current_value}%"
        
    return str(current_value), status_text

if __name__ == '__main__':
    # run_server를 사용하며, 인터벌이 있으므로 debug=True를 끄는 것이 안정적일 수 있습니다.
    app.run(debug=True)
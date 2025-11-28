from dash import Dash, dcc, html, Output, Input, callback
import datetime # 현재 시간을 가져오기 위해 datetime 모듈 사용

# Dash 앱 초기화
app = Dash(__name__)

# 시간 업데이트 주기 설정 (1초마다)
INTERVAL_MS = 1000 

app.layout = html.Div([
    
    # 1. dcc.Interval 컴포넌트: 주기적인 실행을 담당
    dcc.Interval(
        id='interval-component',
        interval=INTERVAL_MS,  # 1000ms = 1초마다 n_intervals를 증가시킴
        n_intervals=0           # 초기 값 설정 (생략 가능)
    ),
    
    # 2. 시간을 표시할 Div 컴포넌트
    html.Div(id='live-update-text', 
             style={'fontSize': 24, 'padding': '10px', 'border': '1px solid #ccc', 'display': 'inline-block'}),
    
    html.Hr(),
    
    # n_intervals 카운트를 표시할 Div
    html.Div(id='interval-count-text', style={'fontSize': 14})
])

# 콜백 함수: dcc.Interval에 의해 주기적으로 실행됨
@callback(
    # 실시간 시간과 카운트 두 가지를 동시에 업데이트합니다.
    Output('live-update-text', 'children'),
    Output('interval-count-text', 'children'),
    
    # dcc.Interval의 n_intervals 속성 변화를 감지하여 콜백을 트리거합니다.
    Input('interval-component', 'n_intervals')
)
def update_time(n):
    """
    n_intervals가 증가할 때마다 실행되어 현재 시간을 반환합니다.
    """
    
    # 현재 시간 문자열 생성
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    time_display = f"현재 서버 시간: {now}"
    
    # n_intervals 카운트 문자열 생성
    count_display = f"인터벌 경과 횟수 (n_intervals): {n}번"
    
    # 두 개의 Output에 해당하는 두 개의 값을 튜플 형태로 반환
    return time_display, count_display


if __name__ == '__main__':
    app.run(debug=True)
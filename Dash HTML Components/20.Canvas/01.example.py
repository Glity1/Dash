# 자바스크립트(JavaScript) API(주로 Canvas API 또는 WebGL)를 사용하여 2D 그래픽, 애니메이션, 게임 그래픽, 또는 복잡한 데이터 시각화를 동적으로 렌더링

import dash
from dash import html

# Dash 앱 초기화
# 참고: debug=True 상태에서 파일 경로 문제나 JS 오류는 콘솔에 표시됩니다.
app = dash.Dash(__name__)

app.layout = html.Div(
    style={'maxWidth': '600px', 'margin': '50px auto'},
    children=[
        html.H3("html.Canvas 컴포넌트 예제 (그림 영역 정의)"),
        
        html.P("아래는 Canvas 컴포넌트입니다. 이 영역에 그림을 그리기 위해서는 JavaScript가 필요합니다."),
        
        # 캔버스 컴포넌트 배치 (ID가 'my-canvas'로 정확히 지정됨)
        html.Canvas(
            id='my-canvas',
            width=500,  # 캔버스 너비 설정
            height=200, # 캔버스 높이 설정
            style={
                'border': '1px solid black',
                'backgroundcolor': '#f0f0f0'
            }
        ),
        
        html.P(id='canvas-output', style={'marginTop': '10px'})
    ]
)

if __name__ == '__main__':
    app.run(debug=True) # run 대신 run_server를 사용하는 것이 권장됩니다.
# 디스크 사용량, 파일 다운로드 진행률, 투표 결과 백분율, 정의된 범위 내의 온도 측정값 등을 표시할 때 유용합니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H2("html.Meter 컴포넌트 시연 (디스크 사용량)"),
    html.P("현재 디스크 사용률: 75%"),

    html.Div([
        html.Label("서버 1 디스크 사용량 (GB):"),
        
        # 🌟 html.Meter 사용 예시 🌟
        html.Meter(
            value=75,    # 현재 사용량 (75GB)
            min=0,       # 최소값 (0GB)
            max=100,     # 최대값 (100GB)
            
            # 50GB 미만은 'Low' 영역 (안전)
            low=50,      
            
            # 80GB 초과는 'High' 영역 (경고)
            high=80,     
            
            # 90GB 초과는 '심각' 영역
            # low와 high 바깥 영역이 됨
            
            # 0GB가 최적의 상태
            optimum=0,   
            
            style={'width': '200px', 'height': '20px', 'verticalAlign': 'middle'}
        )
    ], style={'margin': '20px 0'}),
    
    html.P("브라우저에 따라 게이지가 50%까지는 녹색, 50%~80%는 노란색, 80% 초과는 빨간색으로 표시될 수 있습니다.")
])

if __name__ == '__main__':
    app.run(debug=True)
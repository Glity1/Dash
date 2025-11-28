# 웹 페이지에 **오디오 콘텐츠(소리, 음악, 음성)**를 포함하고 재생

from dash import Dash, html

# Dash 애플리케이션 초기화
app = Dash(__name__)

# 애플리케이션 레이아웃 정의
app.layout = html.Div(
    style={
        'padding': '50px', 
        'fontFamily': 'Arial, sans-serif'
    },
    children=[
        html.H1("Dash html.Audio 컴포넌트 예제 🎧"),
        
        html.P("음악을 재생하려면 아래 플레이어의 재생 버튼을 누르세요."),
        
        # --- html.Audio 컴포넌트 사용 ---
        html.Audio(
            src='/assets/sample_audio.mp3', # assets 폴더에 있는 오디오 파일 경로
            controls=True,                  # 재생 컨트롤러 표시 (필수)
            autoPlay=False,                 # 자동 재생 끄기
            loop=False,                     # 반복 재생 끄기
            style={'width': '100%', 'maxWidth': '500px', 'marginTop': '20px'}
        ),
        
        html.P(
            html.Em("참고: 'sample_audio.mp3' 파일이 'assets' 폴더에 있어야 재생됩니다."),
            style={'marginTop': '10px', 'color': '#777'}
        )
    ]
)

# 애플리케이션 실행 (권장되는 app.run() 사용)
if __name__ == '__main__':
    app.run(debug=True)
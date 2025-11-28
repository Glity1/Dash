# 미디어 요소 내부에서 여러 개의 미디어 소스 파일을 지정하는 데 사용되는 태그입니다.

from dash import Dash, html

app = Dash(__name__)

# 참고: 이 코드를 실행하려면 assets 폴더에 실제 video_high.mp4 및 video_low.ogg 파일이 있어야 합니다.

app.layout = html.Div([

    html.H2("html.Source 컴포넌트 시연 (비디오 대체 소스)"),
    html.P("브라우저 환경에 따라 적절한 비디오 파일을 로드합니다."),

    # 🌟 html.Video 컴포넌트 🌟
    html.Video(
        id='responsive-video',
        # controls 속성을 추가하여 사용자가 재생/정지 등을 제어할 수 있게 함
        controls=True,
        # 자동 재생 및 반복 설정 (muted는 자동 재생 시 필수)
        autoPlay=True,
        loop=True,
        style={'width': '600px', 'maxWidth': '100%'},
        
        # html.Source는 Video의 자식으로 정의되어야 합니다.
        children=[
            # 1. 고화질 MP4 (대부분의 브라우저에서 우선적으로 시도)
            html.Source(
                src='assets/video_high.mp4', 
                type='video/mp4'
            ),
            
            # 2. OGG 형식 (MP4를 지원하지 않는 구형 브라우저를 위한 대체)
            html.Source(
                src='assets/video_low.ogg', 
                type='video/ogg'
            ),
            
            # 3. 모든 소스를 지원하지 않을 경우 표시되는 최종 대체 텍스트
            html.P("죄송합니다. 귀하의 브라우저는 비디오 재생을 지원하지 않습니다.")
        ]
    ),
    
    html.Hr(),
    
    html.Small("참고: 비디오 파일 경로는 실제 assets 폴더 구조에 맞게 설정해야 합니다.", style={'color': '#666'})
])

if __name__ == '__main__':
    app.run(debug=True)
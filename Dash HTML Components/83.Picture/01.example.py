# 다양한 화면 크기, 해상도, 장치 방향 등 특정 조건에 따라 브라우저가 가장 적합한 이미지 파일을 선택하고 로드할 수 있도록 허용하는 컨테이너입니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H2("html.Picture 컴포넌트 시연 (반응형 이미지)"),
    html.P("브라우저 창의 너비를 800px 기준으로 줄이거나 늘려보세요."),

    # 🌟 html.Picture 컨테이너 🌟
    html.Picture(
        id='responsive-image-container',
        children=[
            # 1. html.Source: 첫 번째 조건 (화면 너비가 800px 이상일 때)
            html.Source(
                media="(min-width: 200px)",
                # ⭐ 수정된 경로: ./assets/ -> /assets/ ⭐
                srcSet="/assets/dog.jpg"
            ),
            
            # 2. html.Source: 두 번째 조건 (화면 너비가 450px 이상일 때)
            html.Source(
                media="(min-width: 450px)",
                # ⭐ 수정된 경로: ./assets/ -> /assets/ ⭐
                srcSet="/assets/bird.jpg"
            ),
            
            # 3. html.Img: 기본 폴백 이미지 (가장 마지막에 위치해야 함)
            html.Img(
                # ⭐ 수정된 경로: ./assets/ -> /assets/ ⭐
                src="/assets/smalldog.jpg",
                alt="반응형 이미지 예시",
                style={'width': '100%', 'maxWidth': '100px', 'height': 'auto'}
            )
        ]
    )
])

if __name__ == '__main__':
    # 참고: 이 코드가 실제로 작동하려면 /assets 폴더가 app.py와 같은 레벨에 있어야 합니다.
    app.run(debug=True) # app.run() 대신 app.run_server()를 권장합니다.
# 클라이언트 측 이미지 맵(Client-side Image Map)**을 정의하는 데 사용되는 컨테이너

from dash import Dash, html

app = Dash(__name__)

# 이미지 맵의 이름
MAP_NAME = "planet-map" 

# 이미지는 외부에서 가져온다고 가정합니다.
# 이 이미지를 통해 태양과 행성 부분을 클릭 가능하게 만들 수 있습니다.
# (실제 좌표는 사용되는 이미지에 맞게 조정되어야 합니다.)
IMAGE_SRC = "https://www.w3schools.com/html/workplace.jpg" # 예시 이미지 URL

app.layout = html.Div([
    
    html.H2("html.MapEl을 사용한 이미지 맵 시연"),

    # 1. 🌟 html.Img: useMap 속성을 통해 MapEl과 연결 🌟
    html.Img(
        src=IMAGE_SRC,
        alt="Image Map Example",
        useMap=f"#{MAP_NAME}", # 맵 이름 앞에 반드시 '#'을 붙여야 합니다.
        style={'display': 'block', 'margin': '20px auto', 'border': '1px solid black'}
    ),

    # 2. 🌟 html.MapEl: 이미지 맵 컨테이너 🌟
    html.MapEl(
        name=MAP_NAME, # Img의 useMap과 일치해야 합니다.
        children=[
            # Area 1: 직사각형 영역 (예: 모니터)
            html.Area(
                shape="rect",
                coords="34,44,270,350", # (x1, y1, x2, y2)
                alt="Computer",
                href="https://plotly.com/dash/" # 클릭 시 이동할 링크
            ),
            
            # Area 2: 원형 영역 (예: 커피 컵)
            html.Area(
                shape="circle",
                coords="290,360,60", # (중심x, 중심y, 반지름)
                alt="Coffee",
                href="https://www.google.com/" # 클릭 시 이동할 링크
            )
        ],
        id="image-map-container"
    ),
    
    html.P("이미지(워크플레이스)의 컴퓨터 화면과 커피 컵 부분을 클릭해 보세요. 각각 다른 링크로 이동합니다.")
])

if __name__ == '__main__':
    app.run(debug=True)
# 필요한 라이브러리 임포트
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
        html.H1("Dash html.Area (이미지 맵) 예제"),
        html.P("아래 이미지의 왼쪽 상단(사각형)과 오른쪽 중앙(원) 영역을 클릭해 보세요."),
        
        # 1. html.Img: 이미지 컴포넌트를 정의하고 map을 연결합니다.
        html.Img(
            src='/assets/sample_map.jpg', # assets 폴더에 이미지가 있다고 가정
            useMap='#imagemap_example',  # 사용할 map의 ID를 지정 (반드시 #과 함께 사용)
            alt='이미지 맵 예시',
            style={'border': '2px solid #333'}
        ),
        
        # 2. html.MapEl: 이미지 맵 컨테이너를 정의합니다.
        html.MapEl(
            name='imagemap_example',  # Img의 useMap 값과 일치해야 함
            children=[
                # 3. html.Area 1: 사각형 영역 (왼쪽 상단)
                html.Area(
                    shape='rect',
                    coords='0, 0, 100, 100', # x1, y1, x2, y2 (왼쪽 위 모서리에서 100x100 영역)
                    href='https://plotly.com',
                    alt='Plotly Link',
                    target='_blank'
                ),
                
                # 4. html.Area 2: 원 영역 (오른쪽 중앙)
                html.Area(
                    shape='circle',
                    coords='250, 150, 50', # x, y, radius (중심 좌표 250, 150에서 반지름 50)
                    href='https://dash.plotly.com',
                    alt='Dash Docs Link',
                    target='_blank'
                )
            ]
        )
    ]
)

# 애플리케이션 실행
if __name__ == '__main__':
    app.run(debug=True)
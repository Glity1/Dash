from dash import Dash, html

app = Dash(__name__)

# 외부 URL 또는 'assets' 폴더에 있는 파일 경로를 가정합니다.
# 이 예제는 'assets/dash_logo.png' 파일이 있다고 가정합니다.
IMAGE_PATH = '/assets/dash_logo.png' 
EXTERNAL_IMAGE_URL = 'https://raw.githubusercontent.com/plotly/dash-docs/main/images/dash_logo_inverted.png'

app.layout = html.Div([
    
    html.H2("1. 로컬 이미지 삽입 (assets 폴더 사용)", style={'marginTop': '20px'}),
    
    # 🌟 html.Img 사용 예시 1: 로컬 assets 이미지 🌟
    html.Img(
        # src: assets 폴더의 상대 경로
        src=IMAGE_PATH,
        
        # alt: 이미지를 설명하는 텍스트 (필수 권장)
        alt="Dash 로고 이미지",
        
        # style: 이미지 크기 및 정렬 제어
        style={
            'width': '150px',
            'display': 'block',     # 블록 요소로 만들어
            'margin': '0 auto'      # 가운데 정렬
        },
        id="local-logo"
    ),
    
    html.Hr(style={'margin': '30px 0'}),
    
    html.H2("2. 외부 URL 이미지 삽입"),
    
    # 🌟 html.Img 사용 예시 2: 외부 URL 이미지 🌟
    html.Img(
        src=EXTERNAL_IMAGE_URL,
        alt="Plotly Dash inverted logo",
        style={
            'width': '200px',
            'border': '2px solid #3498DB',
            'padding': '5px'
        },
        id="external-logo"
    ),
])

if __name__ == '__main__':
    app.run(debug=True)
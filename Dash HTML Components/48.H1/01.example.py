from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([
    
    # 🌟 html.H1 사용 예시: 가장 큰 제목 🌟
    html.H1(
        # children: H1 태그 안에 들어갈 텍스트 내용
        children="Dash 애플리케이션의 메인 제목", 
        
        # id: 콜백에서 사용하기 위한 고유 ID
        id="main-page-title",
        
        # style: CSS를 인라인으로 적용
        style={
            'textAlign': 'center',  # 텍스트를 가운데 정렬
            'color': '#1E90FF',    # 제목 색상을 파란색 계열로 지정
            'marginBottom': '30px' # 아래쪽 여백 추가
        }
    ),
    
    html.H2("--- 부제 영역 (H2) ---", style={'textAlign': 'center'}),
    
    html.P("H1은 페이지의 내용을 가장 명확하게 요약하여 전달합니다.")
])

if __name__ == '__main__':
    app.run(debug=True)
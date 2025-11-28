from dash import Dash, html

app = Dash(__name__)

# 외부 HTML 문서의 URL (예시로 Plotly 공식 웹사이트 사용)
EXTERNAL_URL = "https://plotly.com/" 

app.layout = html.Div([
    
    html.H2("html.Iframe 컴포넌트 시연 (권장 방식)", style={'textAlign': 'center'}),
    
    html.P(f"아래 영역은 Iframe을 통해 {EXTERNAL_URL} 페이지를 삽입한 결과입니다."),
    
    # 🌟 html.Iframe 사용 (src 속성 지원) 🌟
    html.Iframe(
        # src: 삽입할 외부 페이지 URL을 지정합니다.
        src=EXTERNAL_URL,
        
        # width, height: 크기 지정
        width="100%",
        height="500px",
        
        # style: 스크롤 및 테두리 제어 (폐지된 scrolling, frameBorder 속성 대신 사용)
        style={
            # overflow: 콘텐츠가 넘칠 때 스크롤바 자동 생성 (scrolling="auto" 역할)
            'overflow': 'auto', 
            # border: 테두리 제거 (frameBorder="0" 역할)
            'border': '0' 
        }, 
        
        id="recommended-iframe"
    ),
    
    html.Hr(),
    
    html.P("Iframe 영역 끝.")
])

if __name__ == '__main__':
    # 서버를 실행합니다.
    app.run(debug=True)
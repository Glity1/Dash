from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([
    
    html.H2("1. 재무 성과 요약"),
    html.P("2025년 1분기 총 매출액은 500만 달러를 기록했습니다."),
    
    # 🌟 html.Hr 사용 예시: 섹션 구분 🌟
    # 상단 콘텐츠와 하단 콘텐츠를 주제별로 구분하는 수평선을 삽입합니다.
    html.Hr(
        # id: 컴포넌트 식별자
        id="section-divider-1",
        
        # style: 수평선의 색상과 두께를 변경할 수 있습니다.
        style={
            'borderTop': '3px solid #FF9800',  # 두께와 색상 지정
            'margin': '30px 0'               # 위아래 여백 추가
        }
    ),
    
    html.H2("2. 시장 점유율 분석"),
    html.P("경쟁사 대비 시장 점유율은 1.2%p 증가한 것으로 분석되었습니다."),
    
    html.Hr(), # 간단하게 기본 스타일의 수평선을 삽입할 수도 있습니다.
    
    html.H6("보고서 끝.")
])

if __name__ == '__main__':
    app.run(debug=True)
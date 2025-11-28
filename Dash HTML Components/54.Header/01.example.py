# 웹 페이지의 특정 구획(Section) 또는 전체 페이지의 소개 콘텐츠(Introductory Content) 또는 **탐색 요소(Navigational Elements)**를 포함하는 컨테이너 역할

from dash import Dash, html, dcc

app = Dash(__name__)

# 헤더에 포함될 간단한 탐색 링크 목록
nav_links = html.Nav(
    [
        html.A("홈", href="/", style={'marginRight': '15px'}),
        html.A("대시보드", href="/dashboard", style={'marginRight': '15px'}),
        html.A("설정", href="/settings"),
    ],
    style={'paddingTop': '10px'}
)

app.layout = html.Div([
    
    # 🌟 html.Header 사용 예시: 페이지의 최상단 섹션 정의 🌟
    html.Header(
        [
            # 로고/주요 제목 (H1)
            html.H1("우리 회사의 분석 플랫폼", style={'color': '#FFFFFF', 'margin': '0'}),
            
            # 탐색 요소
            nav_links
        ],
        # Header 전체에 스타일 적용 (배경색, 패딩 등)
        style={
            'backgroundColor': '#2C3E50',  # 어두운 배경색
            'padding': '20px',
            'borderBottom': '3px solid #1ABC9C' # 구분선
        }, 
        id="app-header"
    ),
    
    # 헤더 아래의 실제 콘텐츠 영역
    html.Div(
        [
            html.H3("분석 결과 시각화"),
            html.P("여기에 주요 그래프와 데이터가 표시됩니다.")
        ],
        style={'padding': '20px'}
    )
])

if __name__ == '__main__':
    app.run(debug=True)
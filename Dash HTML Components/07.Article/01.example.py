# 문서 내에서 독립적으로 재배포되거나 재사용될 수 있는 완성된 콘텐츠 블록을 정의

# 필요한 라이브러리 임포트
from dash import Dash, html

# Dash 애플리케이션 초기화
app = Dash(__name__)

# --- 공통 스타일 정의 ---
ARTICLE_STYLE = {
    'border': '1px solid #ddd',
    'borderRadius': '8px',
    'padding': '20px',
    'marginBottom': '20px',
    'backgroundColor': '#f9f9f9'
}

# 애플리케이션 레이아웃 정의
app.layout = html.Div(
    style={'padding': '30px', 'fontFamily': 'Noto Sans KR, sans-serif'},
    children=[
        html.H1("Dash 블로그 콘텐츠 구조화 (html.Article)"),
        
        # --- 첫 번째 독립적인 게시물 ---
        html.Article(
            style=ARTICLE_STYLE,
            children=[
                html.H2("파이썬과 웹 개발의 만남, Dash의 미래"),
                html.P("Dash는 데이터 과학자가 웹 기술 없이도 상호작용 가능한 웹 애플리케이션을 만들 수 있게 해줍니다. 이는 개발 효율성을 극대화합니다."),
                
                # 작성자 정보는 Article 내부에 Address 태그로 정의
                html.Address([
                    "작성자: 김대시 | ",
                    html.A("문의하기", href="mailto:kimdash@example.com"),
                    html.P("게시일: 2025년 11월 26일", style={'fontSize': 'small'})
                ])
            ]
        ),
        
        # --- 두 번째 독립적인 게시물 ---
        html.Article(
            style=ARTICLE_STYLE,
            children=[
                html.H2("이미지 맵(Area)의 놀라운 활용법"),
                html.P("html.Area 컴포넌트를 html.MapEl과 함께 사용하면 이미지의 특정 영역에만 링크를 부여하여 사용자 경험을 풍부하게 할 수 있습니다."),
                
                # 작성자 정보
                html.Address([
                    "작성자: 플로틀리 | ",
                    html.A("공식 문서", href="https://dash.plotly.com")
                ])
            ]
        )
    ]
)

# 애플리케이션 실행
if __name__ == '__main__':
    app.run(debug=True)
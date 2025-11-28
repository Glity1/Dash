# 웹 문서에서 주요 내용과 간접적으로만 관련이 있는 부가적인 콘텐츠를 담는 데 사용

# 필요한 라이브러리 임포트
from dash import Dash, html

# Dash 애플리케이션 초기화
app = Dash(__name__)

# --- 스타일 정의 ---
MAIN_STYLE = {
    'display': 'flex',
    'justifyContent': 'space-between',
    'padding': '20px',
    'fontFamily': 'Noto Sans KR, sans-serif'
}

ARTICLE_STYLE = {
    'width': '70%',
    'paddingRight': '20px',
}

ASIDE_STYLE = {
    'width': '25%',
    'backgroundColor': '#e8f0fe',  # 하늘색 배경으로 보조 콘텐츠 강조
    'padding': '15px',
    'borderRadius': '5px',
    'fontSize': 'small',
    'borderLeft': '3px solid #007bff'
}

# 애플리케이션 레이아웃 정의
app.layout = html.Div(
    style=MAIN_STYLE,
    children=[
        # 1. 주요 콘텐츠 영역 (html.Article)
        html.Article(
            style=ARTICLE_STYLE,
            children=[
                html.H2("Dash 컴포넌트 학습의 중요성"),
                html.P("Dash의 HTML 컴포넌트를 이해하는 것은 웹 애플리케이션의 시맨틱 구조를 구축하는 데 필수적입니다. `<article>`, `<address>`, 그리고 `<aside>`와 같은 HTML5 태그를 적절히 사용하면 웹 접근성과 SEO를 개선할 수 있습니다."),
                html.P("특히 `<aside>` 태그는 주요 콘텐츠와 간접적으로만 관련된 정보를 담아, 독자에게 추가적인 정보를 제공하면서도 본문의 흐름을 유지할 수 있도록 도와줍니다."),
                # ... 본문 내용 추가
            ]
        ),
        
        # 2. 보조 콘텐츠 영역 (html.Aside)
        html.Aside(
            style=ASIDE_STYLE,
            children=[
                html.H4("⭐ 관련 자료 및 링크", style={'color': '#007bff', 'marginTop': '0'}),
                html.Ul([
                    html.Li(html.A("Dash 공식 문서", href="https://dash.plotly.com", target="_blank")),
                    html.Li(html.A("HTML5 시맨틱 태그 가이드", href="#")),
                    html.Li(html.A("Plotly 그래프 예제", href="#")),
                ]),
                html.P(
                    "이 섹션은 주요 기사 내용과는 독립적이지만, 독자에게 유용한 추가 정보를 제공합니다.",
                    style={'marginTop': '10px'}
                )
            ]
        )
    ]
)

# 애플리케이션 실행
if __name__ == '__main__':
    app.run(debug=True)
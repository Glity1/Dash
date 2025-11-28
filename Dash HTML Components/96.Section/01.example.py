# 문서의 **독립적인 일반 섹션(Generic Section)**을 정의하는 시맨틱(Semantic) 블록 레벨 요소입니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H1("우리 회사 대시보드 소개"),

    html.Hr(),
    
    # 🌟 html.Section 사용 예시 1: 회사 소개 섹션 🌟
    html.Section(
        [
            # 섹션의 내용을 정의하는 제목 (필수)
            html.H2("회사 소개"), 
            
            html.P("우리는 데이터를 시각화하여 비즈니스 의사 결정을 돕는 혁신적인 솔루션을 제공합니다."),
            html.P("Dash와 Plotly를 활용하여 빠르고 안정적인 대시보드를 구축합니다.")
        ],
        id='about-section',
        style={'padding': '20px', 'border': '1px solid #007bff', 'marginBottom': '20px'}
    ),

    # 🌟 html.Section 사용 예시 2: 주요 기능 섹션 🌟
    html.Section(
        [
            # 섹션의 내용을 정의하는 제목
            html.H2("주요 기능"),
            
            html.Ul([
                html.Li("실시간 데이터 스트리밍"),
                html.Li("사용자 정의 가능한 대시보드 레이아웃"),
                html.Li("고급 상호작용 시각화 차트")
            ])
        ],
        id='features-section',
        style={'padding': '20px', 'border': '1px solid #28a745'}
    )
])

if __name__ == '__main__':
    app.run(debug=True)

# 그래서 언제쓰는데?
# html.Section 컴포넌트는 웹사이트나 대시보드 애플리케이션의 정보 구조를 명확히 하고 접근성을 높이는 상황에 실무적으로 사용됩니다. 
# 단순한 레이아웃을 넘어 콘텐츠의 의미를 구조적으로 전달해야 할 때 필수적입니다.
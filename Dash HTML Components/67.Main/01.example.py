# 웹 페이지의 **주요 콘텐츠(Dominant Content)**를 포함하는 컨테이너입니다.

from dash import Dash, html, dcc
import plotly.express as px

app = Dash(__name__)

# 예시 데이터 (Plotly Express 사용)
df = px.data.gapminder().query("year==2007")

# 대시보드의 주요 그래프
main_chart = dcc.Graph(
    id='life-exp-vs-gdp',
    figure=px.scatter(
        df, x="gdpPercap", y="lifeExp", size="pop", color="continent",
        hover_name="country", log_x=True, size_max=60,
        title="2007년 GDP 대비 기대 수명"
    )
)

app.layout = html.Div([
    
    # 1. 보조 콘텐츠: 페이지 헤더
    html.Header(
        html.H1("분석 대시보드", style={'margin': 0}),
        style={'backgroundColor': '#2C3E50', 'color': 'white', 'padding': '15px'}
    ),
    
    # 🌟 2. html.Main 사용 예시: 핵심 콘텐츠 영역 🌟
    html.Main(
        [
            html.H2("주요 분석 결과", style={'textAlign': 'center', 'marginTop': '20px'}),
            html.P("이 영역에는 사용자에게 가장 중요한 그래프와 데이터가 포함됩니다."),
            
            # 메인 콘텐츠 (그래프)
            main_chart,
            
            html.Div(
                "여기는 분석 필터나 주요 통계 요약이 들어갈 수 있습니다.",
                style={'padding': '10px', 'backgroundColor': '#f5f5f5', 'margin': '15px'}
            )
        ],
        id='main-dashboard-content',
        style={'padding': '20px', 'minHeight': '70vh'} # 최소 높이 지정
    ),
    
    # 3. 보조 콘텐츠: 페이지 푸터 (저작권)
    html.Footer(
        html.P("© 2025 Data Analytics Platform. 모든 권리 보유.", style={'margin': 0}),
        style={'backgroundColor': '#ecf0f1', 'padding': '10px', 'textAlign': 'center', 'fontSize': '0.8em'}
    )
])

if __name__ == '__main__':
    app.run(debug=True)
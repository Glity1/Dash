from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([
    
    # 1. 최상위 제목 (H1)
    html.H1("분기별 Dash 앱 사용성 분석 보고서"),
    
    html.Hr(),
    
    # 2. 주요 섹션 제목 (H2)
    html.H2("1. 사용자 참여 지표", style={'color': '#2A52BE'}),
    
    # 🌟 3. 하위 주제/소제목 (H3) 🌟
    html.H3("1.1. 일일 활성 사용자 수 (DAU)", style={'marginLeft': '20px'}),
    html.P("DAU는 전 분기 대비 15% 증가했습니다."),
    
    # 🌟 3. 하위 주제/소제목 (H3) 🌟
    html.H3("1.2. 평균 세션 시간", style={'marginLeft': '20px'}),
    html.P("사용자당 평균 세션 시간은 30초 감소했습니다."),
    
    html.Hr(),

    # 2. 다른 주요 섹션 제목 (H2)
    html.H2("2. 기술적 성능", style={'color': '#2A52BE'}),
    
    # 🌟 3. 하위 주제/소제목 (H3) 🌟
    html.H3("2.1. 로딩 속도 최적화 현황", style={'marginLeft': '20px'}),
    html.P("주요 페이지의 로딩 속도를 100ms 단축했습니다.")
])

if __name__ == '__main__':
    app.run(debug=True)
from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([
    
    # 1. 최상위 제목 (H1)
    html.H1("연간 사업 성과 보고서"),
    
    # 2. 주요 섹션 제목 (H2)
    html.H2("1. 마케팅 성과 분석", style={'color': '#1E7B98'}),
    
    # 3. 하위 주제 (H3)
    html.H3("1.1. 캠페인별 성과 요약", style={'marginLeft': '15px'}),
    
    # 🌟 4. 세부 항목 제목 (H4) 🌟
    html.H4("1.1.1. 소셜 미디어 광고 (H4)", style={'marginLeft': '30px', 'color': '#555'}),
    html.P("소셜 미디어 광고는 전환율 3.5%를 기록했습니다."),
    
    # 🌟 4. 세부 항목 제목 (H4) 🌟
    html.H4("1.1.2. 검색 엔진 마케팅 (H4)", style={'marginLeft': '30px', 'color': '#555'}),
    html.P("검색 엔진을 통한 유입이 전체 트래픽의 60%를 차지했습니다."),
    
    html.Hr(),

    # 3. 다른 하위 주제 (H3)
    html.H3("1.2. 콘텐츠 제작 현황", style={'marginLeft': '15px'}),
    html.P("이번 분기 동안 20개의 새로운 블로그 포스트가 발행되었습니다.")
])

if __name__ == '__main__':
    app.run(debug=True)
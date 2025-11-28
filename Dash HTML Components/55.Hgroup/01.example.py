from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([
    
    # 🌟 html.HGroup 사용 예시 🌟
    html.HGroup(
        [
            # 1. 주 제목 (가장 중요한 제목)
            html.H1("글로벌 시장 예측 보고서 2026"),
            
            # 2. 보조 제목 (부제/슬로건) - HGroup에 의해 H1과 묶입니다.
            html.H2("주요 경제 트렌드 및 기술 혁신 심층 분석"),
            
            # (선택 사항) 더 작은 슬로건을 추가할 수도 있습니다.
            html.H6("데이터 기반 통찰력 제공"),
        ],
        id="report-title-group",
        style={
            'borderLeft': '5px solid #E74C3C', # 시각적 구분
            'paddingLeft': '15px',
            'marginBottom': '30px'
        }
    ),
    
    html.Hr(),
    
    # HGroup 밖의 일반적인 H2는 새로운 섹션의 시작을 의미합니다.
    html.H2("1. 서론 및 방법론"),
    html.P("보고서의 배경과 분석 방법론에 대한 설명입니다.")
])

if __name__ == '__main__':
    app.run(debug=True)
from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([
    
    # 페이지의 가장 중요한 제목 (H1)
    html.H1("Dash 프로젝트: 월간 데이터 분석 보고서"),
    
    html.Hr(),
    
    # 🌟 html.H2 사용 예시 1: 첫 번째 주요 섹션의 제목 🌟
    html.H2(
        children="1. 핵심 성과 지표(KPI) 요약", 
        id="section-kpi",
        style={
            'color': '#00A0B0',  # 강조 색상 적용
            'marginTop': '20px'  # 위쪽 여백 추가
        }
    ),
    html.P("이번 달 매출액과 사용자 성장률에 대한 요약 데이터입니다."),
    
    # 🌟 html.H2 사용 예시 2: 두 번째 주요 섹션의 제목 🌟
    html.H2(
        children="2. 사용자 행동 분석", 
        id="section-behavior",
        style={
            'color': '#00A0B0', 
            'marginTop': '30px' 
        }
    ),
    html.P("사용자 유입 경로 및 앱 내 활동 패턴에 대한 심층 분석 결과입니다.")
])

if __name__ == '__main__':
    app.run(debug=True)
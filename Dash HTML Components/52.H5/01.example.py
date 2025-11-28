from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([
    
    # 1. H1: 최상위 제목
    html.H1("주요 제품 라인업 최종 평가"),
    
    # 2. H2: 주요 섹션
    html.H2("1. 제품 'Alpha'의 시장 분석"),
    
    # 3. H3: 소주제
    html.H3("1.1. 지역별 판매 현황"),
    
    # 4. H4: 세부 항목
    html.H4("1.1.1. 아시아 시장 점유율"),
    
    # 🌟 5. H5: 가장 세부적인 항목 (주석 또는 상세 목록 제목) 🌟
    html.H5("1.1.1.1. 싱가포르 특별 분석 (H5)", 
            style={'marginLeft': '40px', 'color': 'gray', 'fontWeight': 'normal'}),
    html.P("싱가포르에서는 프로모션 기간 동안 5%의 추가 성장이 관찰되었습니다.", 
           style={'marginLeft': '40px'}),
    
    # 🌟 5. H5: 다른 세부 항목 🌟
    html.H5("1.1.1.2. 일본 시장 상세 평가 (H5)", 
            style={'marginLeft': '40px', 'color': 'gray'}),
    html.P("경쟁사 요인으로 인해 예상보다 낮은 실적을 기록했습니다.", 
           style={'marginLeft': '40px'}),
    
    html.Hr(),

    # 4. 다른 H4 항목
    html.H4("1.1.2. 북미 시장 점유율"),
    html.P("북미 시장은 안정적인 성장세를 유지하고 있습니다."),
])

if __name__ == '__main__':
    app.run(debug=True)
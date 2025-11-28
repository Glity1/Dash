from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    # 1. H1: 최상위 제목
    html.H1("회사 데이터 대시보드"),

    # 2. H2: 주요 섹션
    html.H2("주요 매출 지표", style={'marginBottom': '30px'}),

    # 3. H5: 작은 항목 제목
    html.H5("전분기 대비 사용자 증가율 상세 분석"),
    
    html.P("세부적인 분석 결과는 다음과 같습니다."),
    
    # 그래프 또는 데이터 표가 들어갈 자리라고 가정
    html.Div(style={'height': '150px', 'border': '1px dashed #ccc', 'margin': '10px 0'}),
    
    # 🌟 4. H6: 가장 작은 보조 제목 또는 캡션 🌟
    html.H6(
        children="출처: 내부 데이터베이스 (2024년 4분기) *모든 수치는 잠정치임",
        id="data-caption",
        style={
            'textAlign': 'right',   # 오른쪽 정렬
            'fontSize': '0.75em',   # 일반 텍스트보다 작게 설정
            'color': '#888888',     # 회색으로 처리하여 보조 정보임을 표시
            'marginTop': '5px'
        }
    ),
    
    html.Hr(),
    
    # 🌟 4. H6: 법적 고지나 저작권 표시의 제목으로 사용 🌟
    html.H6("© 2025 Company Dashboard. All Rights Reserved."),
    
])

if __name__ == '__main__':
    app.run(debug=True)
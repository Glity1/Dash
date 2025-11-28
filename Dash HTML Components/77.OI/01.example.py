# 단계별 지침, 순위 지정, 시간 순서가 중요한 항목의 나열 등 항목의 순서가 의미를 가질 때 사용합니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H2("1. 기본 순서가 있는 목록 (숫자)"),
    
    # 기본 숫자 목록 (type='1', start=1)
    html.Ol(
        [
            html.Li("데이터 불러오기"),
            html.Li("결측치 처리"),
            html.Li("모델 학습")
        ]
    ),
    
    html.Hr(),
    
    html.H2("2. 로마 숫자로 시작하는 목록"),
    
    # 🌟 html.Ol 속성 사용 예시 🌟
    html.Ol(
        # type='I': 로마 대문자 사용 (I, II, III...)
        type='I', 
        
        # start='5': 번호 매기기를 5(로마 숫자 V)부터 시작
        start='5', 
        
        children=[
            html.Li("결과 시각화 검토"),
            html.Li("대시보드 배포 준비"),
            html.Li("최종 보고서 작성")
        ]
    ),
    
    html.Hr(),
    
    html.H2("3. 역순으로 정렬된 목록"),
    
    # 🌟 html.Ol reversed 속성 사용 예시 🌟
    html.Ol(
        # reversed=True: 목록 순서를 역순으로 표시 (3, 2, 1)
        reversed=True,
        children=[
            html.Li("가장 최근 항목 (3)"),
            html.Li("중간 항목 (2)"),
            html.Li("가장 오래된 항목 (1)")
        ]
    )
])

if __name__ == '__main__':
    app.run(debug=True)
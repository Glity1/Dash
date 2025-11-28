# 웹 페이지에서 메뉴 항목, 할 일 목록, 단계별 지침, 데이터 목록 등 구조화된 항목을 나열할 때 필수적입니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H2("1. 순서가 있는 목록 (html.Ol)"),
    
    # 🌟 html.Ol (Ordered List) 컨테이너 🌟
    html.Ol(
        style={'fontSize': '1.1em'},
        children=[
            # 🌟 html.Li 사용 예시 1: 순서가 있는 항목 🌟
            html.Li("데이터 불러오기 및 전처리"),
            html.Li("모델 학습 및 검증"),
            html.Li("결과 시각화 및 대시보드 배포")
        ]
    ),
    
    html.Hr(),
    
    html.H2("2. 순서가 없는 목록 (html.Ul)"),
    
    # 🌟 html.Ul (Unordered List) 컨테이너 🌟
    html.Ul(
        style={'listStyleType': 'circle', 'color': '#2C3E50'}, # 마커 스타일 변경
        children=[
            # 🌟 html.Li 사용 예시 2: 순서가 없는 항목 🌟
            html.Li("Dash Core Components"),
            html.Li("Dash HTML Components"),
            html.Li("Dash Bootstrap Components", 
                    style={'fontWeight': 'bold'}) # 개별 항목에 스타일 적용 가능
        ]
    )
])

if __name__ == '__main__':
    app.run(debug=True)
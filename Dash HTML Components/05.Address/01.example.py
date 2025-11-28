# 연락처 정보 표시
from dash import Dash, html

# Dash 애플리케이션 초기화
app = Dash(__name__)

# 애플리케이션 레이아웃 정의
app.layout = html.Div(
    style={
        'padding': '20px', 
        'fontFamily': 'Arial, sans-serif'
    },
    children=[
        html.H1("Dash html.Address 컴포넌트 예제"),
        
        html.P("이 앱은 연락처 정보를 포함하는 <address> 태그를 사용하여 작성되었습니다."),
        
        html.Hr(), # 수평선
        
        # --- html.Address 컴포넌트 사용 ---
        html.Footer([
            html.P("문서 정보 및 연락처:"),
            
            html.Address([
                # 이메일 링크를 위한 html.A
                html.A(
                    "문의: example@dashapp.com",
                    href="mailto:example@dashapp.com"
                ),
                html.Br(), # 줄 바꿈
                
                # 전화번호
                "전화: (02) 1234-5678",
                html.Br(),
                
                # 실제 주소
                "주소: 서울특별시 대시구 플로틀리로 123",
                html.Br(),
                
                # 저자 이름
                "© 2025. 대시 앱 제작자"
            ],
            style={'borderLeft': '3px solid #ccc', 'paddingLeft': '10px'}) # 시각적 구분을 위한 스타일
        ])
    ]
)

# 애플리케이션 실행
if __name__ == '__main__':
    app.run(debug=True)
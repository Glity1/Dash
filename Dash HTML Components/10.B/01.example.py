# html.B는 텍스트를 굵게(bold) 표시하는 데 사용되는 컴포넌트

# 필요한 라이브러리 임포트
from dash import Dash, html

# Dash 애플리케이션 초기화
app = Dash(__name__)

# 애플리케이션 레이아웃 정의
app.layout = html.Div(
    style={
        'padding': '50px', 
        'fontFamily': 'Noto Sans KR, sans-serif',
        'lineHeight': '1.6'
    },
    children=[
        html.H1("Dash html.B 컴포넌트 예제"),
        
        # 1. html.B 사용 (시각적 구분)
        html.P([
            "이 문장은 ",
            html.B("키워드"),
            "를 굵게 표시하여 독자의 ",
            html.B("주의를 끌기"),
            " 위해 ",
            html.B("html.B"),
            " 컴포넌트를 사용합니다. 이것은 중요성이 아닌 시각적 구분입니다."
        ]),
        
        html.Hr(),
        
        # 2. html.Strong 사용 (의미론적 중요성)
        html.P([
            "반면에, ",
            html.Strong("이 문장은 매우 중요합니다."),
            " 이 정보는 절대 잊어서는 안 되는 ",
            html.Strong("핵심적인 사항"),
            "이므로 ",
            html.Strong("html.Strong"),
            " 컴포넌트를 사용했습니다."
        ]),
        
        html.Hr(),
        
        html.P([
            "결론적으로, ",
            html.B("굵게만 보이고 싶을 때는 B"),
            "를, ",
            html.Strong("정말 중요함을 강조하고 싶을 때는 Strong"),
            "을 사용하세요."
        ])
    ]
)

# 애플리케이션 실행
if __name__ == '__main__':
    app.run(debug=True)
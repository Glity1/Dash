# 강제 줄 바꿈(Line Break)**을 삽입

import dash
from dash import html

app = dash.Dash(__name__)

app.layout = html.Div(
    style={'maxWidth': '400px', 'margin': '50px auto'},
    children=[
        html.H3("html.Br (줄 바꿈) 컴포넌트 예제"),
        
        # Br을 사용하지 않은 일반적인 P 태그
        html.P(
            "이것은 하나의 문단입니다. 줄 바꿈 없이 텍스트가 계속됩니다. 브라우저 창 크기에 따라 자동으로 줄이 바뀝니다."
        ),
        
        # Br을 사용하여 강제로 줄 바꿈을 삽입한 경우
        html.P(
            [
                "우편 주소:", 
                html.Br(), # 첫 번째 줄 바꿈
                "서울특별시 강남구 테헤란로 123",
                html.Br(), # 두 번째 줄 바꿈
                "Dash 건물 10층 (우) 06130"
            ]
        ),
        
        # Br을 여러 개 사용하여 간격 추가 (하지만 CSS로 간격을 제어하는 것이 더 권장됨)
        html.P(
            [
                "텍스트 사이에 간격을 추가합니다.",
                html.Br(),
                html.Br(), # 두 번의 줄 바꿈으로 약간의 추가 공백 생성
                "추가 공백이 삽입된 줄입니다."
            ]
        )
    ]
)

if __name__ == '__main__':
    app.run(debug=True)
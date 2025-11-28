# 용어가 문서나 주변 단락에서 처음 정의되거나 주요하게 설명될 때 사용
# 기술 문서, 용어집, 개념 설명 등에서 특정 단어의 정의를 명확하게 표시할 때 사용됩니다.

import dash
from dash import html

app = dash.Dash(__name__)

app.layout = html.Div(
    style={'maxWidth': '600px', 'margin': '50px auto'},
    children=[
        html.H3("html.Dfn 컴포넌트 예제 (정의 용어)"),
        
        # Dfn 사용 예시
        html.P([
            "데이터 분석에서 가장 중요한 개념 중 하나는 ",
            html.Dfn(
                "이상치(Outlier)", 
                style={'fontStyle': 'italic', 'fontWeight': 'bold', 'color': '#0056b3'}
            ),
            "입니다. 이상치란 다른 관측치들의 패턴에서 크게 벗어나는 데이터 포인트를 의미합니다. "
            "이러한 이상치는 모델의 성능에 큰 영향을 줄 수 있으므로 식별하고 처리해야 합니다."
        ]),
        
        html.Hr(),
        
        # 용어집 스타일 예시 (Dl, Dt, Dd와 함께 사용)
        html.H4("설명 목록(Dl) 내 Dfn 사용"),
        html.Dl([
            html.Dt([
                html.Dfn("랜더링", style={'fontWeight': 'bold'}) # 용어
            ]),
            html.Dd(
                "웹 브라우저가 HTML, CSS, JavaScript 등의 파일을 해석하여 "
                "사용자에게 화면에 보이는 결과물로 변환하는 과정입니다." # 정의
            )
        ])
    ]
)

if __name__ == '__main__':
    app.run(debug=True)

# 문서에서 삭제되었거나 더 이상 유효하지 않은 텍스트 범위를 나타내는 데 사용

import dash
from dash import html

app = dash.Dash(__name__)

app.layout = html.Div(
    style={'maxWidth': '600px', 'margin': '50px auto'},
    children=[
        html.H3("html.Del 컴포넌트 예제 (삭제된 텍스트)"),
        
        # 1. 가격 변경 예시 (Del과 Ins 동시 사용)
        html.Div([
            html.H4("제품 특별 할인!"),
            html.P([
                "원래 가격: ",
                html.Del(
                    "₩50,000",
                    dateTime='2025-11-20', # 삭제된 시점 기록
                    style={'color': 'red', 'fontSize': '1.1em'}
                ),
                html.Br(),
                "새로운 가격: ",
                html.Ins(
                    "₩35,000",
                    cite='/promotions/sale_event', # 삽입된 정보의 출처 기록 (예시)
                    style={'color': 'green', 'fontWeight': 'bold', 'fontSize': '1.2em'}
                )
            ])
        ], style={'border': '1px solid #ccc', 'padding': '15px', 'marginBottom': '30px'}),
        
        html.Hr(),
        
        # 2. 문서 개정 이력 예시 (dateTime 속성 사용)
        html.P([
            "이 문구는 ",
            html.Del(
                "삭제되어야 합니다.", 
                dateTime='2025-11-25T14:30Z' # ISO 8601 형식으로 정확한 시간 기록
            ),
            " 최종 검토를 거쳤습니다."
        ])
    ]
)

if __name__ == '__main__':
    app.run(debug=True)
# 콘텐츠를 표시하거나 숨길 수 있는 위젯을 생성

import dash
from dash import html, dcc

app = dash.Dash(__name__)

app.layout = html.Div(
    style={'maxWidth': '700px', 'margin': '50px auto'},
    children=[
        html.H3("html.Details 컴포넌트 예제 (접기/펼치기)"),
        
        # 1. 기본 (접힌 상태)
        html.Details(
            style={'border': '1px solid #ccc', 'padding': '10px', 'marginBottom': '15px', 'borderRadius': '5px'},
            children=[
                # Summary: 항상 보이는 제목
                html.Summary(
                    "자주 묻는 질문: Dash는 무엇인가요?", 
                    style={'fontWeight': 'bold', 'cursor': 'pointer'}
                ),
                # Details: 접히거나 펼쳐지는 내용
                html.P("Dash는 Plotly가 만든 Python 웹 애플리케이션 프레임워크입니다."),
                html.Ul([
                    html.Li("데이터 과학 앱 구축에 최적화되어 있습니다."),
                    html.Li("웹 브라우저에서 실행되지만 Python 코드로 작성됩니다.")
                ])
            ]
        ),
        
        # 2. open=True (기본적으로 펼쳐진 상태)
        html.Details(
            open=True, # 🚨 기본적으로 펼쳐진 상태로 시작
            style={'border': '1px solid #007bff', 'padding': '10px', 'marginBottom': '15px', 'borderRadius': '5px', 'backgroundColor': '#e3f2fd'},
            children=[
                # Summary: 항상 보이는 제목
                html.Summary(
                    "데이터 설정 옵션 (기본 펼침)", 
                    style={'fontWeight': 'bold', 'cursor': 'pointer', 'color': '#007bff'}
                ),
                # Details: 접히거나 펼쳐지는 내용
                html.Div([
                    html.P("데이터 정렬 방식을 선택하세요:"),
                    dcc.RadioItems(
                        options=[
                            {'label': '최신순', 'value': 'new'},
                            {'label': '오래된순', 'value': 'old'}
                        ],
                        value='new',
                        style={'marginTop': '5px'}
                    )
                ])
            ]
        )
    ]
)

if __name__ == '__main__':
    app.run(debug=True)
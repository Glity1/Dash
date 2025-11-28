# html.Details (<details>) 컴포넌트와 함께 사용되어, 사용자가 클릭하여 추가 정보를 보이거나 숨길 수 있는 (토글) 상호작용 위젯의 제목 또는 요약을 제공합니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H2("html.Summary 컴포넌트 시연 (접기/펴기)"),
    html.P("요약 제목을 클릭하여 상세 정보를 확인하세요."),

    # 🌟 1. html.Details 컴포넌트 (전체 컨테이너) 🌟
    html.Details(
        # open=True 속성을 추가하면, 페이지 로드 시 기본적으로 펼쳐진 상태가 됩니다.
        open=False, 
        id='detail-widget',
        
        # html.Details의 자식 요소로 Summary와 콘텐츠가 정의됩니다.
        children=[
            # 2. html.Summary 컴포넌트 (클릭 가능한 제목/요약)
            html.Summary(
                [
                    html.Strong("데이터 세부 정보 및 출처") # ⬅️ 요약 제목
                ],
                style={'cursor': 'pointer', 'color': '#3498db'} # 클릭 가능한 스타일 추가
            ),
            
            # 3. 상세 콘텐츠 (Summary를 클릭하면 토글됨)
            html.Div(
                [
                    html.P("이 보고서에 사용된 데이터는 내부 CRM 시스템에서 추출되었습니다."),
                    html.Ul([
                        html.Li("데이터 범위: 2024년 1월 ~ 2025년 10월"),
                        html.Li("갱신 주기: 매일 오전 3시 (자동)"),
                    ])
                ],
                style={'paddingLeft': '20px', 'borderLeft': '3px solid #eee'}
            )
        ]
    ),
    
    html.Hr(),
    
    html.P("위젯의 기본 상태는 '닫힘'으로 설정되어 있습니다.")
])

if __name__ == '__main__':
    app.run(debug=True)
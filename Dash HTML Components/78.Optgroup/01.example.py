# 항목이 많은 드롭다운 목록에서 사용자가 원하는 옵션을 더 쉽고 빠르게 찾을 수 있도록 목록을 분류하여 가독성과 사용자 경험(UX)을 향상

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H2("html.Optgroup 컴포넌트 시연 (드롭다운 그룹화)"),

    html.Label("지역을 선택하세요:"),

    # 🌟 html.Select 컨테이너 🌟
    html.Select(
        id='location-select',
        style={'padding': '10px', 'fontSize': '1.1em', 'width': '300px'},
        children=[
            
            # 1. 🌟 html.Optgroup 사용 예시: 주요 도시 그룹 🌟
            html.Optgroup(
                label="주요 도시 (Core Cities)", # 그룹의 제목
                children=[
                    html.Option("서울", value="SEOUL"),
                    html.Option("부산", value="BUSAN"),
                    html.Option("인천", value="INCHEON")
                ]
            ),
            
            # 2. html.Optgroup 사용 예시: 기타 지역 그룹 
            html.Optgroup(
                label="기타 지역",
                children=[
                    html.Option("제주", value="JEJU"),
                    html.Option("울산", value="ULSAN"),
                    html.Option("대구", value="DAEGU")
                ]
            ),
            
            # 3. html.Optgroup 사용 예시: 비활성화된 그룹
            html.Optgroup(
                label="해외 지역 (비활성화)",
                disabled=True, # 이 그룹의 모든 옵션은 선택할 수 없습니다.
                children=[
                    html.Option("뉴욕", value="NYC"),
                    html.Option("런던", value="LDN")
                ]
            )
        ]
    )
])

if __name__ == '__main__':
    app.run(debug=True)
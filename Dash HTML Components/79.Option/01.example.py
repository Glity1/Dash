# 역할: html.Select 컴포넌트(드롭다운 목록) 내에서 사용자가 선택할 수 있는 개별 항목을 정의합니다.
# 구성: <option> 태그는 반드시 html.Select 또는 html.Optgroup 컴포넌트의 자식으로 포함되어야 합니다.
# 핵심 속성:
# value: 필수 속성이며, 사용자가 해당 옵션을 선택했을 때 서버로 전송되거나 Dash 콜백에서 사용될 실제 데이터 값을 지정합니다. 이 값은 화면에 표시되는 텍스트와 다를 수 있습니다.
# children: 드롭다운 목록에서 사용자에게 시각적으로 표시되는 텍스트를 지정합니다.
# selected: 이 속성을 True로 설정하면 해당 옵션이 드롭다운 목록에서 기본값으로 선택된 상태로 표시됩니다.
# disabled: 이 속성을 True로 설정하면 해당 옵션을 선택할 수 없도록 비활성화합니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H2("html.Option 컴포넌트 시연 (드롭다운 항목)"),

    html.Label("데이터 필터링 기준:"),

    # 🌟 html.Select 컨테이너 🌟
    html.Select(
        id='filter-select',
        style={'padding': '10px', 'fontSize': '1.1em', 'width': '300px'},
        children=[
            # 1. Option: 화면 텍스트와 전송 값이 일치하지 않는 경우
            html.Option(
                children="최근 1주일 데이터", # 사용자에게 보이는 텍스트
                value="LAST_WEEK"           # 콜백으로 전송되는 실제 값
            ),
            
            # 2. Option: 기본 선택 항목
            html.Option(
                children="최근 1개월 데이터", 
                value="LAST_MONTH",
                selected=True # 페이지 로드 시 이 항목이 기본 선택됨
            ),
            
            # 3. Option: 비활성화 항목
            html.Option(
                children="최근 1년 데이터 (준비 중)", 
                value="LAST_YEAR",
                disabled=True # 선택 불가
            ),
            
            # 4. Optgroup 내 Option 항목들
            html.Optgroup(
                label="사용자 지정",
                children=[
                    html.Option("직접 기간 입력", value="CUSTOM")
                ]
            )
        ]
    )
])

if __name__ == '__main__':
    app.run(debug=True)
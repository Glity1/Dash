# 사용자에게 드롭다운 목록 또는 스크롤 가능한 목록 형태를 제공하여, 미리 정의된 옵션들 중에서 하나 또는 여러 항목을 선택할 수 있도록 하는 폼(Form) 요소입니다.

from dash import Dash, html, dcc, Input, Output

app = Dash(__name__)

app.layout = html.Div([

    html.H2("html.Select 컴포넌트 시연 (드롭다운)"),
    html.P("가장 좋아하는 과일을 하나 선택하세요:"),

    # 🌟 html.Select 컴포넌트 (단일 선택) 🌟
    html.Select(
        id='fruit-selector',
        children=[
            # 'value' 대신 'selected=True'를 사용하여 초기 선택 값 설정
            html.Option('사과', value='apple', selected=True), # ⬅️ 수정됨
            html.Option('바나나', value='banana'),
            html.Option('체리', value='cherry', disabled=True), 
            html.Option('딸기', value='strawberry'),
        ],
        # 🚫 value 속성을 완전히 제거
        style={'padding': '10px', 'fontSize': '16px'}
    ),
    
    html.Hr(),
    
    # 🌟 html.Select (다중 선택 및 size 설정) 🌟
    html.P("좋아하는 색상을 여러 개 선택하세요 (Ctrl/Shift 키 사용):"),
    html.Select(
        id='color-selector',
        multiple=True,  # 다중 선택 가능
        size=4,         # 4줄이 항상 보이도록 설정
        children=[
            # 다중 선택이므로, 선택을 원하는 모든 Option에 selected=True 설정
            html.Option('빨간색', value='red', selected=True),   # ⬅️ 수정됨
            html.Option('파란색', value='blue', selected=True),  # ⬅️ 수정됨
            html.Option('초록색', value='green'),
            html.Option('노란색', value='yellow'),
            html.Option('검은색', value='black'),
        ],
        # 🚫 value 속성을 완전히 제거
        style={'width': '200px', 'fontSize': '16px'}
    ),

    html.Div(id='output-selection', style={'marginTop': '20px', 'fontWeight': 'bold'})
])


# 콜백: 선택된 값을 받아서 화면에 표시
@app.callback(
    Output('output-selection', 'children'),
    [Input('fruit-selector', 'value'),
     Input('color-selector', 'value')]
)
def update_output(selected_fruit, selected_colors):
    # selected_colors는 다중 선택이므로 항상 리스트입니다.
    # selected_fruit는 단일 선택이지만, 선택 해제(전체 옵션이 선택 안됨) 시 None이 될 수 있습니다.
    
    if selected_fruit is None:
        fruit_msg = "선택된 과일이 없습니다."
    else:
        fruit_msg = f"선택된 과일: {selected_fruit}"
        
    # selected_colors가 None이 아닌지 확인하여 안전하게 join 처리
    if selected_colors is None or not selected_colors:
         color_msg = "선택된 색상이 없습니다."
    else:
         color_msg = f"선택된 색상: {', '.join(selected_colors)}"
    
    return [html.P(fruit_msg), html.P(color_msg)]


if __name__ == '__main__':
    app.run(debug=True)
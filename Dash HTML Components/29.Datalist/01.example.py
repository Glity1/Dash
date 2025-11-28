# 사용자 입력 필드(주로 html.Input)에 자동 완성(autocomplete) 옵션 목록을 제공하는 데 사용

import dash
from dash import html, dcc

app = dash.Dash(__name__)

# 자동 완성 옵션 리스트
cities = ['서울', '부산', '대구', '인천', '광주', '대전', '울산']

app.layout = html.Div(
    style={'maxWidth': '600px', 'margin': '50px auto'},
    children=[
        html.H3("html.Datalist 컴포넌트 예제"),
        
        html.P("여기에 도시 이름을 입력하세요. 자동 완성 제안이 나타납니다."),
        
        # 1. 입력 필드 (html.Input)
        # 중요: list 속성을 Datalist의 ID와 연결해야 합니다.
        dcc.Input(
            id='city-input',
            type='text',
            list='city-suggestions',  # <datalist>의 ID와 연결
            placeholder='도시 이름을 입력하세요...',
            style={'width': '100%', 'padding': '10px', 'fontSize': '16px'}
        ),
        
        # 2. 데이터 리스트 (html.Datalist)
        # 이 요소 자체는 화면에 보이지 않습니다.
        html.Datalist(
            id='city-suggestions', # Input의 list 속성과 일치해야 함
            children=[
                html.Option(value=city) for city in cities
            ]
        ),
        
        html.Hr(),
        
        html.Div(id='output-area', style={'marginTop': '20px'})
    ]
)

# 선택된 값을 표시하는 간단한 콜백
from dash.dependencies import Input, Output

@app.callback(
    Output('output-area', 'children'),
    Input('city-input', 'value')
)
def display_value(value):
    if value:
        return f"현재 입력 값: {value}"
    return "입력 중..."

if __name__ == '__main__':
    app.run(debug=True)
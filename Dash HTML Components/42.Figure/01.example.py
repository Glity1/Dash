# dcc.Graph 컴포넌트 (Plotly 그래프)나 다른 미디어 요소(이미지 등)를 감싸고, 
# 여기에 html.Figcaption 컴포넌트를 사용하여 제목이나 캡션(설명)을 제공하는 구조를 만들 때 유용

import dash
from dash import html
from dash import dcc
import plotly.express as px

# 1. Dash 앱 초기화
app = dash.Dash(__name__)

# 2. Plotly Express를 사용하여 간단한 그래프 생성
df = px.data.iris()
fig = px.scatter(
    df, 
    x="sepal_width", 
    y="sepal_length", 
    color="species",
    title="아이리스 데이터 산점도"
)

# 3. html.Figure를 사용한 레이아웃 정의
app.layout = html.Div([
    html.H1("html.Figure 컴포넌트 사용 예시"),
    
    # html.Figure 컴포넌트 시작
    html.Figure(
        style={
            'border': '1px solid #ccc', # 경계를 추가하여 Figure 영역 표시
            'padding': '15px',
            'margin': '20px auto',
            'width': '80%'
        },
        children=[
            # Figure 안에 dcc.Graph 컴포넌트 포함
            dcc.Graph(
                id='iris-scatter-plot',
                figure=fig
            ),
            
            # Figure의 설명(캡션)을 위한 Figcaption 컴포넌트
            html.Figcaption(
                '그림 1. 붓꽃(Iris) 데이터셋을 이용한 산점도 그래프입니다.',
                style={
                    'textAlign': 'center', 
                    'fontStyle': 'italic', 
                    'paddingTop': '10px',
                    'color': '#555'
                }
            )
        ]
    )
    # html.Figure 컴포넌트 끝
])

# 4. 앱 실행
if __name__ == '__main__':
    # 디버그 모드로 앱을 실행합니다.
    app.run(debug=True)
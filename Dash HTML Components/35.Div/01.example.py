# 스타일링(CSS) 또는 스크립트(JavaScript) 작업을 위해 요소들을 그룹화하는 목적으로만 사용

import dash
from dash import html, dcc
import plotly.express as px

# 예시 데이터 생성
df = px.data.iris()
fig = px.scatter(df, x="sepal_width", y="sepal_length", color="species")

app = dash.Dash(__name__)

app.layout = html.Div(
    # 최상위 Div: 전체 앱 컨테이너
    style={
        'fontFamily': 'Arial, sans-serif', 
        'padding': '10px'
    },
    children=[
        html.H1("Dash Layout with html.Div"),
        
        # 1. 사이드바 영역 Div
        html.Div(
            style={
                'width': '25%', 
                'float': 'left', 
                'padding': '15px', 
                'backgroundColor': '#f8f9fa', 
                'borderRight': '1px solid #dee2e6'
            },
            children=[
                html.H4("컨트롤 패널"),
                html.P("데이터 필터를 여기에 배치합니다."),
                dcc.Dropdown(
                    options=[{'label': i, 'value': i} for i in df['species'].unique()],
                    value='setosa',
                    id='species-dropdown'
                )
            ]
        ),
        
        # 2. 메인 콘텐츠 영역 Div
        html.Div(
            style={
                'width': '75%', 
                'float': 'right', 
                'padding': '15px'
            },
            children=[
                html.H4("데이터 시각화"),
                # Plotly Graph 컴포넌트를 Div 안에 배치
                dcc.Graph(
                    id='example-graph',
                    figure=fig
                )
            ]
        ),
        
        # 3. Floating을 해제하기 위한 클리어 Div (필수)
        html.Div(style={'clear': 'both'})
    ]
)

if __name__ == '__main__':
    app.run(debug=True)
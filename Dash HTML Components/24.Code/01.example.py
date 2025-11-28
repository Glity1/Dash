# 문장 내의 인라인 코드 조각에 사용하는 방법과, html.Pre와 결합하여 여러 줄의 코드 블록을 표시하는 방법

import dash
from dash import html

app = dash.Dash(__name__)

app.layout = html.Div(
    style={'maxWidth': '700px', 'margin': '50px auto'},
    children=[
        html.H3("html.Code 컴포넌트 예제"),
        
        # 1. 인라인 코드 조각 사용
        html.P([
            "파이썬에서 변수를 선언할 때는 ",
            html.Code("my_variable = 10"),
            "와 같이 사용하며, 함수를 정의할 때는 ",
            html.Code("def my_function():"),
            " 키워드를 사용합니다."
        ], style={'fontSize': '1.1em', 'marginBottom': '30px'}),
        
        html.Hr(),
        
        # 2. 여러 줄의 코드 블록 표현 (html.Pre 안에 html.Code 사용)
        html.H4("코드 블록 예시 (html.Pre + html.Code)"),
        
        # Pre 태그: 줄 바꿈과 공백을 유지하고, Code 태그: 내용을 코드 형식으로 지정
        html.Pre(
            html.Code(
                """
import pandas as pd
import numpy as np

# 데이터프레임 생성
df = pd.DataFrame({
    'A': np.random.rand(5),
    'B': np.random.rand(5)
})

print(df.head())
                """
            ),
            style={
                'backgroundColor': '#f4f4f4', 
                'padding': '10px', 
                'overflowX': 'auto', # 내용이 길 경우 스크롤바 추가
                'border': '1px solid #ddd'
            }
        )
    ]
)

if __name__ == '__main__':
    app.run(debug=True)
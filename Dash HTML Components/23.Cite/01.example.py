# 창작물(creative work)의 제목을 나타낼 때 사용

import dash
from dash import html

app = dash.Dash(__name__)

app.layout = html.Div(
    style={'maxWidth': '600px', 'margin': '50px auto'},
    children=[
        html.H3("html.Cite 컴포넌트 예제"),
        
        # 1. 영화 제목 인용
        html.P([
            "가장 좋아하는 영화 중 하나는 ",
            html.Cite("기생충 (Parasite)"),
            "이며, 이 영화는 2019년 칸 영화제에서 황금종려상을 수상했습니다."
        ], style={'fontSize': '1.1em', 'marginBottom': '20px'}),
        
        # 2. 책 제목 인용
        html.P([
            "조지 오웰의 소설 ",
            html.Cite("1984"),
            "는 디스토피아 문학의 대표작으로 꼽힙니다."
        ], style={'fontSize': '1.1em', 'marginBottom': '20px'}),
        
        # 3. 인용 블록 내에서 출처 인용
        html.Blockquote(
            [
                html.P("우리는 꿈을 꾸는 존재입니다. 그리고 현실을 창조하는 존재입니다."),
                html.Footer([
                    "출처: ",
                    html.Cite("인셉션 (Inception)")
                ], style={'marginTop': '10px', 'display': 'block'})
            ],
            style={
                'borderLeft': '3px solid #ccc',
                'paddingLeft': '15px',
                'fontStyle': 'italic'
            }
        )
    ]
)

if __name__ == '__main__':
    app.run(debug=True)
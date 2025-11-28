from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div(
    style={
        'padding': '50px', 
        'fontFamily': 'Verdana, sans-serif'
    },
    children=[
        html.H1("Dash html.Abbr 컴포넌트 예제"),
        
        html.P([
            "아래 문장에서 ",
            
            html.Abbr(
                "CSS", # children: 표시될 약어
                title="Cascading Style Sheets"
            ),
            "는 웹 페이지의 스타일을 정의하는 데 사용됩니다."
        ]),
        
        html.P([
            "저는 ",
            html.Abbr(
                "NASA", 
                title="National Aeronautics and Space Administration"
            ),
            "의 우주 탐사에 관심이 많습니다."
        ]),
        
        html.P(
            "마우스를 올렸을 때 전체 의미가 툴팁으로 나타나는지 확인해 보세요."
        )
    ]
)

if __name__ == '__main__':
    app.run(debug=True)
# html.Ul은 HTML <ul> 태그(순서 없는 리스트, unordered list)를 그대로 감싼 Dash 컴포넌트예요.
# 즉, 불릿 리스트(• 항목들) 를 만들 때 쓰는 컨테이너라고 생각하면 됩니다. 

# 이 코드는 Dash에서 html.Ul과 html.Li를 사용해
# "기본 불릿 리스트(할 일 목록)"를 만드는 예제입니다.
# 목적: Ul이 항목들을 묶는 컨테이너, Li가 각 항목이라는 구조를
#       비전공자 기준으로 직관적으로 이해하도록 돕는 것입니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div(
    style={"padding": "40px", "fontFamily": "sans-serif"},
    children=[
        html.H3("예제 1: html.Ul로 기본 불릿 리스트 만들기"),

        html.P("오늘의 할 일 체크리스트:"),

        html.Ul(
            # children에 Li 리스트를 넣어서 불릿 리스트 구성
            children=[
                html.Li("Dash 튜토리얼 1개 따라 하기"),
                html.Li("Plotly Express 예제 코드 2개 실행해 보기"),
                html.Li("공부한 내용 노트에 정리하기"),
            ],
            # 기본 ul 스타일 조금만 손보기
            style={
                "listStyleType": "disc",   # 불릿 모양: disc / circle / square 등
                "paddingLeft": "20px",     # 왼쪽 여백
                "fontSize": "16px",
            },
        ),

        html.P(
            "※ 순서가 중요하지 않은 단순 목록이므로, "
            "ordered list(ol)가 아니라 unordered list(ul)를 사용했습니다."
        ),
    ],
)

if __name__ == "__main__":
    app.run(debug=True)

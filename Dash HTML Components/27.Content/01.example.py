# 현재 웹 표준에서 완전히 제거
# 섀도우 루트(Shadow Root)에 삽입될 DOM 노드를 지정

import dash
from dash import html

app = dash.Dash(__name__)

# 참고: 이 컴포넌트는 사용하지 않는 것이 좋습니다.
app.layout = html.Div(
    style={'maxWidth': '600px', 'margin': '50px auto'},
    children=[
        html.H3("html.Content 컴포넌트 예제 (사용 비권장)"),
        
        # html.Content 사용 예시
        html.Content(
            [
                html.P("이 콘텐츠는 <content> 태그로 감싸져 있습니다."),
                html.P("하지만 이 태그는 HTML 표준에서 제거되었으며, 웹 컴포넌트에서는 <slot>이 대체했습니다."),
                html.P("사용 시 브라우저 콘솔에 경고가 발생할 수 있습니다.")
            ],
            style={
                'border': '2px dashed red',
                'padding': '15px',
                'backgroundColor': '#fff0f0'
            }
        ),
        
        html.Hr(),
        
        # 권장되는 방식 (html.Div 사용)
        html.H4("권장되는 방식 (html.Div 사용)"),
        html.Div(
            [
                html.P("이 콘텐츠는 표준 <div> 태그로 감싸져 있습니다. 이 방식을 사용하세요.")
            ],
            style={
                'border': '2px solid green',
                'padding': '15px',
                'backgroundColor': '#f0fff0'
            }
        )
    ]
)

if __name__ == '__main__':
    app.run_server(debug=True)
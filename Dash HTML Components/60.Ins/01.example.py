from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H2("제품 가격 개정 기록"),

    html.P([
        "이전 가격은 ",
        # 🌟 삭제된 텍스트 (줄 긋기) 🌟
        html.Del(
            "1,200,000원",
            cite="http://example.com/changelog#v1.1",
            datetime="2025-01-15T10:00:00Z",
            style={'color': 'red', 'textDecoration': 'line-through'}
        ),
        "이었으며, 현재 가격은 ",
        # 🌟 삽입된/추가된 텍스트 (밑줄) 🌟
        html.Ins(
            "990,000원",
            cite="http://example.com/changelog#v2.0",
            datetime="2025-11-27T15:30:00Z",
            style={'color': 'green', 'fontWeight': 'bold'}
        ),
        "으로 변경되었습니다."
    ]),
    
    html.Hr(),

    html.H4("새로운 약관 문구"),
    
    html.P([
        "모든 사용자는 다음 약관에 동의해야 합니다. ",
        # 🌟 단순 삽입 텍스트 🌟
        html.Ins(
            "추가적으로, 개인 정보 보호 정책에 대한 동의가 필요합니다.",
            style={'textDecoration': 'underline'} # 밑줄을 명확히 지정
        )
    ])
])

if __name__ == '__main__':
    app.run_server(debug=True)
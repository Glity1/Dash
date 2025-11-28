# 1990년대 중반 넷스케이프 네비게이터(Netscape Navigator) 브라우저가 레이아웃을 위해 도입했던 비표준 태그였습니다.
# 현재 모든 현대적인 브라우저에서 지원되지 않습니다.

from dash import Dash, html

app = Dash(__name__)

# CSS를 사용하여 두 버튼 사이에 간격을 만듭니다.
app.layout = html.Div([

    html.H2("html.Spacer 대체 방법 (Flexbox)"),
    html.P("요소 사이에 30px의 간격을 만듭니다."),

    # 🌟 부모 Div에 Flexbox를 적용하고 gap 속성으로 간격 제어 🌟
    html.Div(
        [
            html.Button("버튼 A", id='btn-a', style={'padding': '10px 20px'}),
            
            # (html.Spacer를 사용하지 않습니다.)
            
            html.Button("버튼 B", id='btn-b', style={'padding': '10px 20px'})
        ],
        style={
            'display': 'flex',
            # ⬅️ 이 속성이 버튼 사이에 30px의 간격을 생성합니다.
            'gap': '30px', 
            'marginTop': '20px'
        }
    ),
    
    html.Hr(),
    
    html.P("아래는 margin을 이용한 간격 제어 예시입니다."),
    
    # 🌟 Margin을 이용한 간격 제어 🌟
    html.Button(
        "버튼 C", 
        id='btn-c', 
        style={
            'padding': '10px 20px',
            # ⬅️ 이 버튼 오른쪽에 50px 간격을 만듭니다.
            'marginRight': '50px' 
        }
    ),
    html.Button("버튼 D", id='btn-d', style={'padding': '10px 20px'})
])

if __name__ == '__main__':
    app.run(debug=True)
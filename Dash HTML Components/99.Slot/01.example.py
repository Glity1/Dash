from dash import Dash, html

app = Dash(__name__)

# [1. assets/custom-card.js 파일을 로드하는 스크립트]
html_script = html.Script(src="/assets/custom-card.js")

app.layout = html.Div([
    
    html_script,

    html.H2("html.Slot 개념 시연 (최종 오류 수정)"),
    html.P("html.Div에 허용되지 않는 'is' 속성을 제거하여 실행합니다."),

    html.Div(
        id='my-custom-card-container',
        children=[
            
            html.H3(
                "✅ 슬롯 삽입 제목", 
                **{'data-slot': 'header'} 
            ),
            
            # 3. 기본 슬롯에 삽입될 콘텐츠
            html.P("이것은 카드의 본문(기본 슬롯) 내용입니다."),
            html.Ul([
                html.Li("데이터 1"),
                html.Li("데이터 2")
            ])
        ],
        className='my-card-container',
        style={'border': '2px solid black', 'padding': '15px', 'display': 'block'}
    )
])

if __name__ == '__main__':
    app.run(debug=True)
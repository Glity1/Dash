# 텍스트 콘텐츠의 **윗부분에 위치(Superscript)**하는 작은 문자를 정의하는 시맨틱 인라인 요소입니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H2("html.Sup 컴포넌트 시연 (위 첨자)"),
    
    html.Div(
        [
            html.P([
                "수학 공식: ",
                "원의 면적은 ",
                html.Strong([
                    "πr", 
                    html.Sup("2") # ⬅️ 위 첨자 (제곱)
                ]),
                "입니다."
            ]),
            
            html.P([
                "상표 기호: ",
                "제품명은 Dash Plotly",
                html.Sup("™") # ⬅️ 위 첨자 (상표 기호)
            ]),
            
            html.P([
                "각주 참조: ",
                "이 데이터는 2025년 보고서를 기반으로 합니다.",
                html.A(html.Sup("1"), href="#footnote-1") # ⬅️ 각주 링크를 위한 위 첨자
            ])
        ],
        style={'padding': '15px', 'border': '1px dashed #2ecc71'}
    ),
    
    html.Hr(),

    # 각주 참조가 실제로 작동할 수 있도록 Footer에 각주 내용 배치
    html.Div(id='footnote-1', children=[
        html.Small("1. 데이터 출처: 내부 재무팀 보고서, 2025년 3분기.", style={'color': '#666'})
    ])
])

if __name__ == '__main__':
    app.run(debug=True)
# 텍스트 콘텐츠 중에서 **"작은 글씨(Side Comments)"**나 "면책 조항(Disclaimer)" 등 
# 법적 고지, 저작권, 주석 등 덧붙이는 글을 나타내는 데 사용되는 시맨틱(Semantic) 인라인 요소입니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H1("분석 대시보드"),
    html.P("핵심 비즈니스 데이터를 시각화한 결과입니다."),

    # 🌟 주요 콘텐츠와 구분되는 작은 정보 🌟
    html.Div(
        [
            html.P("2025년 3분기 매출 성장률: 15.5%"),
            
            # html.Small을 사용하여 데이터 출처 및 면책 조항 표시
            html.Small([
                "이 데이터는 잠정치이며, 감사 결과에 따라 변경될 수 있습니다.",
                html.Br(), # 줄바꿈
                "자세한 사항은 재무팀에 문의하십시오."
            ], 
            style={'display': 'block', 'color': '#777', 'marginTop': '5px'})
        ],
        style={'border': '1px solid #ccc', 'padding': '15px', 'marginBottom': '30px'}
    ),

    html.Hr(),
    
    # 🌟 일반적인 웹사이트 하단 사용 예시 🌟
    html.Footer(
        [
            html.Small("Copyright © 2025. Dash Study Group. All rights reserved.", 
                       style={'display': 'block', 'textAlign': 'center'})
        ]
    )
])

if __name__ == '__main__':
    app.run(debug=True)
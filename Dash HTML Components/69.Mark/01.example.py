# 검색 결과 페이지에서 사용자가 입력한 검색어와 일치하는 텍스트를 강조

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H2("html.Mark 컴포넌트 시연 (하이라이트)"),
    
    html.P([
        "이 문서는 현재 ",
        # 🌟 html.Mark 사용 예시 1: 키워드 강조 🌟
        html.Mark("데이터 분석"),
        " 플랫폼의 기능을 설명합니다. ",
        
        "가장 중요한 요소는 실시간 ",
        html.Mark(
            "시각화",
            # style 속성을 사용하여 기본 노란색 배경을 변경할 수도 있습니다.
            style={'backgroundColor': '#90EE90', 'padding': '2px'} 
        ),
        " 기능입니다."
    ]),
    
    html.Hr(),
    
    html.Div([
        html.H4("검색 결과 예시"),
        html.P([
            "보고서의 핵심은 ",
            html.Mark("성장률"),
            "에 대한 심층 분석입니다. 이는 모든 주주들에게 ",
            html.Mark("성장률"),
            "의 중요성을 인지시키는 데 도움이 됩니다."
        ])
    ])
])

if __name__ == '__main__':
    app.run(debug=True)
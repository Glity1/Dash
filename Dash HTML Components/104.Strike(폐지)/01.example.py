# 텍스트 콘텐츠에 **가로줄(취소선)**을 표시하는 인라인 요소입니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H2("html.Strike 컴포넌트 시연 (폐기됨)"),
    html.P("이 컴포넌트는 사용하지 않는 것을 권장합니다."),

    html.Ul([
        html.Li([
            "원가: ",
            # 🌟 html.Strike 사용 예시 (취소선) 🌟
            html.Strike("50,000원"), 
            " ➡️ 현재 가격: 30,000원"
        ], style={'marginBottom': '10px'}),
        
        # --- 권장되는 대체 컴포넌트 사용 ---
        
        html.Li([
            "삭제된 내용 (html.Del 사용): ",
            html.Del("이 문장은 완전히 제거되었습니다."),
            " [최신 버전 내용]"
        ], style={'marginBottom': '10px', 'color': 'red'}),
        
        html.Li([
            "정확하지 않은 내용 (html.S 사용): ",
            html.S("2024년 데이터가 가장 최신입니다."),
            " ➡️ 2025년 데이터가 최신입니다."
        ], style={'color': 'darkblue'})
    ])
])

if __name__ == '__main__':
    app.run(debug=True)
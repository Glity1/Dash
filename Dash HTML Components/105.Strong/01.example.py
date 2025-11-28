# 텍스트 콘텐츠의 **강한 중요성(Strong Importance)**을 나타내는 데 사용되는 시맨틱 인라인 요소입니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H2("html.Strong 컴포넌트 시연 (강한 중요성 강조)"),
    
    # 🌟 일반적인 경고/주의 사항에 사용 🌟
    html.Div(
        [
            html.P([
                "경고: 데이터 업데이트 중에는 시스템의 ",
                html.Strong("절대 전원을 끄지 마십시오."), # ⬅️ 강한 중요성 강조
                " 데이터 손실이 발생할 수 있습니다."
            ]),
            html.P([
                "오늘의 가장 중요한 지표는 ",
                html.Strong("순이익률"), # ⬅️ 강한 중요성 강조
                "이며, 어제 대비 3% 증가했습니다."
            ])
        ],
        style={'border': '1px solid #e74c3c', 'padding': '15px', 'backgroundColor': '#fdeded'}
    ),
    
    html.Hr(),
    
    html.P([
        "시각적 강조 vs. 의미론적 강조:",
        html.Br(),
        html.B("이것은 html.B로, 단순히 굵게 표시됩니다. (시각적)"),
        html.Br(),
        html.Strong("이것은 html.Strong으로, 중요함을 의미합니다. (의미론적)")
    ])
])

if __name__ == '__main__':
    app.run(debug=True)
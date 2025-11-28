from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H2("⚠️ html.Plaintext 컴포넌트 시연 (사용 금지 태그)"),
    
    html.Div(
        [
            html.P("아래의 내용이 일반 텍스트로 처리됩니다."),
            
            # 🌟 html.Plaintext 사용 예시 🌟
            # 이 태그가 존재하면, 브라우저가 이 뒤의 모든 내용을 텍스트로 간주합니다.
            html.Plaintext(
                "이것은 <b>굵은</b> 텍스트입니다. "
                "이 텍스트는 <p>단락</p> 태그가 포함되어 있지만, "
                "태그로 해석되지 않고 그대로 화면에 출력됩니다."
            ),
            
            # ❗️❗️ 주의: 이 라인 이후의 내용(예: </plaintext>의 닫는 태그가 없으므로)은 
            # 브라우저에 따라 다르게 해석되거나, 또는 다음 컴포넌트들이 텍스트로 보일 수 있습니다.
            
            # html.P("이 단락은 Plaintext 태그의 효과 때문에 보이지 않거나 텍스트로만 나타날 수 있습니다.")
        ],
        style={'border': '1px solid red', 'padding': '10px'}
    ),
    
    html.Hr(),
    
    html.H2("✅ 권장 대안: html.Pre와 html.Code 사용"),
    
    # 🌟 권장 대안 예시 🌟
    html.Pre(
        html.Code(
            "function example() {\n"
            "  console.log('이것은 포맷팅된 코드입니다.');\n"
            "}",
            style={'backgroundColor': '#eee', 'padding': '10px'}
        ),
        style={'border': '1px solid green'}
    )
])

if __name__ == '__main__':
    app.run(debug=True)
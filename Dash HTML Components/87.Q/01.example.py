# 짧은 인용문(Short Inline Quotation)을 정의하는 데 사용되는 인라인(Inline) 시맨틱 요소입니다.

from dash import Dash, html

app = Dash(__name__)

# 인용문의 출처 URL (가상의 출처)
QUOTE_SOURCE_URL = "https://www.example.com/philosophy"

app.layout = html.Div([

    html.H2("html.Q 컴포넌트 시연 (인라인 짧은 인용)"),
    
    html.P([
        "철학자 소크라테스는 그의 지혜를 요약하며 다음과 같이 말했습니다: ",
        
        # 🌟 html.Q 사용 예시 🌟
        html.Q(
            "나는 내가 아무것도 모른다는 것을 안다.", 
            
            # cite 속성을 사용하여 인용 출처 URL을 명시합니다.
            cite=QUOTE_SOURCE_URL, 
            
            id='socrates-quote'
        ),
        
        " 이 문장은 겸손과 지식의 한계에 대한 그의 깊은 통찰을 보여줍니다."
    ]),
    
    html.Hr(),
    
    html.P([
        html.Strong("참고:"),
        " 브라우저 콘솔에서 'socrates-quote' 요소의 'cite' 속성을 확인하면, ",
        html.Code(QUOTE_SOURCE_URL),
        "이 지정되어 있음을 알 수 있습니다."
    ])
])

if __name__ == '__main__':
    app.run(debug=True)
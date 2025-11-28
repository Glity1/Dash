# 외부 CSS 스타일시트 파일을 웹 페이지에 연결하는 것입니다.

from dash import Dash, html

# 외부 CSS 파일을 CDN URL로 지정 (예: Font Awesome)
EXTERNAL_CSS_URL = "https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css"

app = Dash(__name__) 

app.layout = html.Div([
    
    # 🌟 html.Link 컴포넌트: Font Awesome CSS 연결 🌟
    # Dash가 이 Link 태그를 HTML <head> 섹션에 삽입합니다.
    html.Link(
        rel='stylesheet',
        href=EXTERNAL_CSS_URL,
        type='text/css',
        id='fontawesome-link'
    ),
    
    html.H2("html.Link를 통한 외부 CSS 연결 시연"),
    
    html.P("아래는 연결된 Font Awesome CSS를 사용하여 표시된 아이콘입니다."),
    
    html.Div([
        # CSS가 작동하면, 이 <i> 태그는 아이콘으로 표시됩니다.
        html.I(
            className="fas fa-check-circle", 
            style={'fontSize': '30px', 'color': '#2ECC71', 'marginRight': '10px'}
        ),
        html.I(
            className="fas fa-times-circle", 
            style={'fontSize': '30px', 'color': '#E74C3C'}
        )
    ], style={'fontSize': '2em'})
])

if __name__ == '__main__':
    app.run(debug=True)
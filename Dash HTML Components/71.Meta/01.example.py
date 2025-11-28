# HTML 문서 자체에 대한 메타데이터(Metadata), 즉 데이터에 대한 데이터를 제공하는 데 사용됩니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H2("html.Meta 컴포넌트 시연"),

    # 🌟 1. html.Meta: 문자 인코딩 설정 (Charset) 🌟
    # ⭐ 오류 수정: charset -> charSet ⭐
    html.Meta(
        charSet='UTF-8'
    ),
    
    # 🌟 2. html.Meta: 뷰포트 설정 (반응형 웹의 필수 요소) 🌟
    html.Meta(
        name='viewport',
        content='width=device-width, initial-scale=1.0'
    ),
    
    # 🌟 3. html.Meta: 페이지 설명 (SEO) 🌟
    html.Meta(
        name='description',
        content='Dash를 이용한 반응형 데이터 분석 플랫폼입니다.'
    ),
    
    # 🌟 4. html.Meta: 새로고침 설정 🌟
    # httpEquiv는 허용된 속성이므로 그대로 사용합니다.
    html.Meta(
        httpEquiv='refresh',
        content='3600'
    ),
    
    html.Hr(),
    
    html.P("html.Meta 태그는 사용자에게 보이지 않지만, 브라우저와 검색 엔진에게 중요한 정보를 제공합니다.")
])

if __name__ == '__main__':
    app.run(debug=True)
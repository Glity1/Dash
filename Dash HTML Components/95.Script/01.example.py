# 웹 페이지에 실행 가능한 코드, 주로 JavaScript 코드를 포함시키거나 외부 파일에서 가져와 실행하도록 지시하는 역할을 합니다.

from dash import Dash, html

app = Dash(__name__)

# 인라인 JavaScript 코드
INLINE_JS_CODE = """
alert('페이지 로드가 완료되었습니다! (JavaScript 실행됨)');
console.log('html.Script 내부의 인라인 JavaScript가 실행되었습니다.');
"""

app.layout = html.Div([

    # 🌟 html.Script 사용 예시 1: 인라인 JavaScript 실행 🌟
    html.Script(
        children=[INLINE_JS_CODE],
        type='text/javascript'
    ),
    
    html.H2("html.Script 컴포넌트 시연"),
    html.P("페이지가 로드되면 상단에 JavaScript Alert 창이 나타납니다."),
    
    html.Hr(),
    
    # 🌟 html.Script 사용 예시 2: 외부 파일 로드 (가정) 🌟
    # 실제 이 파일이 assets 폴더에 있어야 작동합니다.
    html.Script(src="/assets/external_library.js"), 
    
    html.Div(id='output-div')
])

if __name__ == '__main__':
    app.run(debug=True)

# // [그래서 언제 쓸껀데?]

# // Dash 컴포넌트로는 구현하기 어렵거나, 이미 잘 만들어진 외부 상용/오픈소스 JS 라이브러리를 앱에 통합해야 할 때 필수적입니다.
# // 지도/지리 정보 시스템(GIS): Leaflet.js, Mapbox GL JS와 같은 고급 지도 라이브러리를 로드하고 초기화할 때.
# // 고급 시각화: Plotly.js에서 기본적으로 지원하지 않는 특정 D3.js 기반의 커스텀 시각화 기능을 추가할 때.
# // 서드파티 위젯: 외부 챗봇 위젯, 고객 지원 팝업, 광고 스크립트, 또는 특정 폰트(Web Font) 로딩 스크립트 등을 삽입할 때.
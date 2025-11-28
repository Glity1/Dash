from dash import Dash, dcc, html, Input, Output, callback

# suppress_callback_exceptions=True: 라우팅 시 초기 로드 오류를 방지합니다.
app = Dash(__name__, suppress_callback_exceptions=True)

# ----------------------------------------------------
# 1. 각 페이지의 레이아웃 정의
# ----------------------------------------------------

# 페이지 1 레이아웃
page_1_layout = html.Div([
    html.H2('📊 데이터 분석 페이지'),
    html.P('여기는 /page1 경로입니다.'),
    html.P(dcc.Link('홈으로 돌아가기', href='/')) 
])

# 페이지 2 레이아웃
page_2_layout = html.Div([
    html.H2('⚙️ 설정 및 관리 페이지'),
    html.P('여기는 /page2 경로입니다.'),
    html.P(dcc.Link('홈으로 돌아가기', href='/'))
])

# ----------------------------------------------------
# 2. 메인 레이아웃: URL 추적 컴포넌트 포함
# ----------------------------------------------------

app.layout = html.Div([
    # 🌟 dcc.Location 컴포넌트: URL 경로 변경을 감지합니다. 🌟
    # refresh=False: 전체 페이지 새로고침을 방지하고 콜백만 실행합니다.
    dcc.Location(id='url', refresh=False), 
    
    html.H1('dcc.Location을 이용한 기본 라우팅 예제'),
    
    # 페이지 이동을 위한 링크들 (dcc.Link를 사용하여 부드러운 전환)
    html.Div([
        dcc.Link('홈( / )', href='/', style={'marginRight': '20px'}),
        dcc.Link('페이지 1 ( /page1 )', href='/page1', style={'marginRight': '20px'}),
        dcc.Link('페이지 2 ( /page2 )', href='/page2'),
    ], style={'padding': '10px 0'}),

    html.Hr(),
    
    # 3. 라우팅된 페이지 내용이 표시될 영역
    html.Div(id='page-content')
])

# ----------------------------------------------------
# 4. 콜백: URL 경로에 따라 페이지 내용 업데이트
# ----------------------------------------------------

@callback(
    # 'page-content' Div의 내용(children)을 변경합니다.
    Output('page-content', 'children'),
    # 'url' 컴포넌트의 'pathname' (경로) 속성 변화를 감지합니다.
    Input('url', 'pathname')
)
def display_page(pathname):
    """현재 URL 경로(pathname)에 따라 표시할 레이아웃을 결정합니다."""
    
    if pathname == '/page1':
        return page_1_layout
    elif pathname == '/page2':
        return page_2_layout
    elif pathname == '/':
        return html.Div([
            html.H3('환영합니다!'),
            html.P('상단의 링크를 클릭하여 페이지를 전환해보세요.')
        ])
    
    # 정의되지 않은 경로 처리
    return html.H3(f'⚠️ 404 Error: 요청하신 페이지 ({pathname})를 찾을 수 없습니다.')

if __name__ == '__main__':
    app.run(debug=True)
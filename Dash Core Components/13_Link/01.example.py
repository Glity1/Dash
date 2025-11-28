from dash import Dash, dcc, html, Input, Output, callback

# suppress_callback_exceptions=True: 라우팅 콜백이 초기 로드 시 모든 ID를 찾지 못할 때 발생하는 오류를 방지합니다.
app = Dash(__name__, suppress_callback_exceptions=True)

# ----------------------------------------------------
# 1. 각 페이지의 레이아웃 정의
# ----------------------------------------------------

# --- Page 1 레이아웃 ---
page_1_layout = html.Div([
    html.H2('여기는 Page 1입니다.', style={'color': '#007bff'}),
    html.P('dcc.Link를 사용하여 페이지 새로고침 없이 이동했습니다.'),
    dcc.Link('홈으로 돌아가기', href='/', style={'fontSize': '18px'})
])

# --- Page 2 레이아웃 ---
page_2_layout = html.Div([
    html.H2('여기는 Page 2입니다.', style={'color': '#28a745'}),
    html.P('URL 경로가 /page2로 변경되었습니다.'),
    dcc.Link('홈으로 돌아가기', href='/', style={'fontSize': '18px'})
])

# ----------------------------------------------------
# 2. 메인 레이아웃 및 링크 정의
# ----------------------------------------------------

app.layout = html.Div([
    # URL 위치 추적 컴포넌트 (라우팅의 핵심)
    # refresh=False로 설정하여 브라우저의 전체 새로고침을 방지합니다.
    dcc.Location(id='url', refresh=False), 
    
    html.H1('Dash Link 컴포넌트 예제'),
    html.P('아래 링크를 클릭하여 페이지를 전환하세요.'),
    
    # dcc.Link 사용 예시 1: Page 1로 이동
    dcc.Link('Page 1 (파란색)', href='/page1', style={'marginRight': '20px', 'color': '#007bff', 'fontSize': '20px'}),
    
    # dcc.Link 사용 예시 2: Page 2로 이동
    dcc.Link('Page 2 (녹색)', href='/page2', style={'color': '#28a745', 'fontSize': '20px'}),
    
    html.Hr(),
    
    # 라우팅된 페이지 내용이 표시될 영역
    html.Div(id='page-content') 
])

# ----------------------------------------------------
# 3. 콜백: URL 경로에 따라 페이지 내용 업데이트 (라우팅 로직)
# ----------------------------------------------------

@callback(
    Output('page-content', 'children'),
    Input('url', 'pathname') # dcc.Location의 pathname 속성을 입력으로 받음
)
def display_page(pathname):
    """URL 경로에 따라 다른 레이아웃을 반환합니다."""
    
    if pathname == '/page1':
        return page_1_layout
    elif pathname == '/page2':
        return page_2_layout
    elif pathname == '/':
        # 홈 (루트) 경로일 때 보여줄 내용
        return html.P('링크를 클릭하세요.', style={'fontSize': '16px', 'marginTop': '20px'})
    
    # 정의되지 않은 경로 (404 처리)
    return html.H3(f'404 - 페이지를 찾을 수 없습니다: {pathname}')

if __name__ == '__main__':
    app.run(debug=True)
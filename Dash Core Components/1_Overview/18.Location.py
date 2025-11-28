from dash import Dash, dcc, html, Input, Output

app = Dash(__name__, suppress_callback_exceptions=True)

app.layout = html.Div([
    dcc.Location(id='url', refresh=False), 

    html.Div(
        style={'padding': '10px', 'borderBottom': '1px solid #ccc', 'marginBottom': '20px'},
        children=[
            dcc.Link('홈으로 가기', href='/', style={'marginRight': '20px'}),
            dcc.Link('페이지 1 (대시보드)', href='/page-1', style={'marginRight': '20px'}),
            dcc.Link('페이지 2 (설정)', href='/page-2'),
        ]
    ),

    html.Div(id='page-content')
])

def render_page_content(pathname):
    """URL의 pathname에 따라 보여줄 내용을 결정하는 함수"""
    
    if pathname == '/':
        return html.Div([
            html.H2('홈 페이지입니다.', className='text-2xl font-bold mb-4'),
            html.P('Dash의 dcc.Location 컴포넌트 덕분에 새로고침 없이 페이지가 이동했습니다!'),
        ], style={'padding': '20px'})
    
    elif pathname == '/page-1':
        return html.Div([
            html.H2('페이지 1: 대시보드', className='text-2xl font-bold mb-4'),
            html.P('이곳은 실제 데이터 시각화 대시보드가 들어갈 영역입니다.'),
        ], style={'padding': '20px'})

    elif pathname == '/page-2':
        return html.Div([
            html.H2('페이지 2: 설정 페이지', className='text-2xl font-bold mb-4'),
            html.P('사용자 환경 설정을 변경하는 컴포넌트가 위치합니다.'),
        ], style={'padding': '20px'})

    return html.Div([
        html.H1("404: 페이지를 찾을 수 없습니다.", style={'color': 'red'}),
        html.P(f"요청하신 경로: {pathname}")
    ], style={'padding': '20px'})


@app.callback(Output('page-content', 'children'),
              [Input('url', 'pathname')]) 
def display_page(pathname):
    return render_page_content(pathname)


if __name__ == '__main__':
    app.run(debug=True)
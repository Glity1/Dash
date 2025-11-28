# 컴포넌트를 사용하여 대시보드 애플리케이션의 상단에 주요 탐색 메뉴를 구성하는 방법

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.Header(
        [
            html.H1("Dash 분석 포털", style={'margin': 0, 'color': 'white'}),
            
            # 🌟 html.Nav 사용 예시: 주 탐색 블록 정의 🌟
            html.Nav(
                [
                    # html.A는 앵커 태그로, 링크를 만듭니다.
                    html.A(
                        "홈", 
                        href="/", 
                        style={'textDecoration': 'none', 'color': 'white', 'padding': '5px 10px'}
                    ),
                    html.A(
                        "실적", 
                        href="/performance", 
                        style={'textDecoration': 'none', 'color': 'white', 'padding': '5px 10px'}
                    ),
                    html.A(
                        "설정", 
                        href="/settings", 
                        style={'textDecoration': 'none', 'color': 'white', 'padding': '5px 10px'}
                    ),
                    html.A(
                        "로그아웃", 
                        href="/logout", 
                        style={'textDecoration': 'none', 'color': 'white', 'padding': '5px 10px'}
                    )
                ],
                # Nav 컨테이너에 스타일 적용
                style={
                    'display': 'flex',
                    'gap': '20px'
                }
            )
        ],
        style={
            'backgroundColor': '#34495E',
            'padding': '10px 20px',
            'display': 'flex',
            'justifyContent': 'space-between',
            'alignItems': 'center'
        }
    ),
    
    html.Main(
        html.P("여기에 선택된 메뉴에 따른 대시보드 콘텐츠가 표시됩니다.", style={'padding': '20px'})
    )
])

if __name__ == '__main__':
    app.run(debug=True)
# 사용하면 시각적으로 움직이는 텍스트를 만들 수는 있으나

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H2("⚠️ html.Marquee 컴포넌트 시연 (폐지된 태그)"),
    html.P("이 태그는 최신 웹 표준에서 권장되지 않습니다."),

    # 🌟 html.Marquee 사용 예시 🌟
    html.Marquee(
        # children: 스크롤될 텍스트
        children="긴급 공지: 시스템 업데이트가 오늘 밤 11시에 예정되어 있습니다. 백업을 완료해 주십시오.", 
        
        # behavior: 스크롤 방식 ('scroll', 'slide', 'alternate')
        behavior='alternate', 
        
        # direction: 움직이는 방향 ('left', 'right', 'up', 'down')
        direction='left',
        
        # scrollamount: 이동 속도 (픽셀 단위)
        scrollamount="5",
        
        # loop: 반복 횟수 (-1은 무한 반복)
        loop="-1",
        
        style={
            'backgroundColor': '#F8D7DA',  # 연한 빨간색 배경
            'color': '#721C24',           # 짙은 빨간색 텍스트
            'padding': '10px',
            'border': '1px solid #F5C6CB'
        },
        id='announcement-marquee'
    ),
    
    html.Hr(),
    
    html.P("위 텍스트가 오른쪽과 왼쪽을 반복하며 움직이는 것을 확인하세요.")
])

if __name__ == '__main__':
    app.run(debug=True)
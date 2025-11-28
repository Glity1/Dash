# 잘안씀 Abbr 기능은 같지만 불필요한 복잡성만 더했다.

from dash import Dash, html

# Dash 애플리케이션 초기화
app = Dash(__name__)

# 애플리케이션 레이아웃 정의
app.layout = html.Div(
    style={
        'padding': '50px', 
        'fontFamily': 'Verdana, sans-serif'
    },
    children=[
        html.H1("Dash html.Acronym 컴포넌트 예제 (⚠️ HTML5에서 권장되지 않음)"),
        
        html.P([
            "저는 ",
            
            # --- html.Acronym 컴포넌트 사용 ---
            html.Acronym(
                "NATO", # children: 표시될 두문자어
                # title: 마우스를 올렸을 때 나타날 전체 풀이
                title="North Atlantic Treaty Organization" 
            ),
            "의 역사에 대해 연구하고 있습니다."
        ]),
        
        html.P(
            # 현재는 <abbr>를 사용해야 한다는 안내 문구
            html.Strong("참고:"), 
            " HTML5에서는 <acronym> 대신 ",
            html.Code("html.Abbr"),
            "을 사용하는 것이 권장됩니다."
        )
    ]
)

# 애플리케이션 실행
if __name__ == '__main__':
    app.run_server(debug=True)
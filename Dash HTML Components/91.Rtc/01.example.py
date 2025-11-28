# 루비 주석(Ruby Annotation) 내에서 복잡하거나 여러 줄의 루비 주석을 그룹화할 때 사용됩니다. 
# 특히 하나의 기본 텍스트(html.Rb)에 **여러 종류의 주석 텍스트(html.Rt)**를 달거나, 여러 기본 텍스트와 주석을 하나의 그룹으로 묶어 특정 스타일링을 적용할 때 유용합니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H2("html.Rtc 컴포넌트 시연 (복수 루비 주석)"),
    html.P("Rtc는 여러 Rt(주석 텍스트)를 그룹화하는 데 사용됩니다."),

    html.Div([
        
        # 🌟 html.Ruby 컨테이너 🌟
        html.Ruby(
            [
                # 1. html.Rb: 기본 텍스트
                html.Rb("日本"), 
                
                # 2. html.Rtc: 첫 번째 주석 그룹 (발음)
                html.Rtc(
                    [
                        html.Rt("にほん"), # 발음 주석
                    ],
                    style={'color': 'blue'} # 이 주석 그룹에 스타일 적용
                ),
                
                # 3. html.Rtc: 두 번째 주석 그룹 (의미)
                html.Rtc(
                    [
                        html.Rt("Japan"), # 의미 주석
                    ],
                    # 두 번째 주석 그룹에 다른 스타일 적용
                    style={'color': 'green', 'fontSize': '0.7em', 'marginTop': '5px'} 
                )
            ],
            style={'fontSize': '3em', 'lineHeight': '1.2'}
        ),
        
        html.P("위 예시에서는 '日本' 위에 파란색으로 'にほん'이, 그 아래에 초록색으로 'Japan'이 표시되도록 구조화할 수 있습니다.")
    ])
])

if __name__ == '__main__':
    app.run(debug=True)
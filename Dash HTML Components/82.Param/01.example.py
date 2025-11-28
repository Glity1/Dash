# HTML 문서에 삽입된 **플러그인 콘텐츠(예: <object> 또는 폐지된 <applet>)에 매개변수(Parameter)**를 전달하는 데 사용되는 태그
# <param> 대신 전용 태그의 속성이나 자바스크립트를 통해 설정됩니다.


from dash import Dash, html

app = Dash(__name__)

# 플래시 파일 URL (예시)
FLASH_SWF_URL = "/assets/my_flash_animation.swf"

app.layout = html.Div([

    html.H2("html.Param 컴포넌트 시연 (ObjectEl 내부)"),

    html.P("이 컴포넌트는 외부 플러그인 콘텐츠(예: Flash)에 설정값을 전달하는 데 사용됩니다."),

    # 🌟 html.ObjectEl 컨테이너 🌟
    html.ObjectEl(
        data=FLASH_SWF_URL,
        type="application/x-shockwave-flash",
        width="400",
        height="300",
        children=[
            # 🌟 html.Param 사용 예시 1: 초기 설정값 전달 🌟
            html.Param(
                name="movie", # 플래시에서 사용할 매개변수 이름
                value=FLASH_SWF_URL
            ),
            
            # 🌟 html.Param 사용 예시 2: 자동 재생 설정 🌟
            html.Param(
                name="wmode",
                value="transparent" # 배경 모드를 투명하게 설정
            ),
            
            # 🌟 html.Param 사용 예시 3: 추가적인 설정값 전달 🌟
            html.Param(
                name="quality",
                value="high" # 플래시 품질 설정
            ),
            
            # 리소스 로드 실패 시 대체 콘텐츠
            html.P("🚨 Flash 콘텐츠를 로드할 수 없습니다. 브라우저에서 플러그인 지원을 확인하세요.")
        ]
    )
])

if __name__ == '__main__':
    app.run(debug=True)
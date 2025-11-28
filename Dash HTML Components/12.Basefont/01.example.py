# 현재 웹 개발 환경에서는 사용을 권장하지 않는, 구식(Obsolete) 기능
# HTML 문서의 기본 글꼴, 크기 및 색상을 설정하는 데 사용되던 컴포넌트

import dash
from dash import html

# Dash 앱 초기화
app = dash.Dash(__name__)

app.layout = html.Div(
    [
        # 1. Basefont 컴포넌트 배치 (최신 브라우저에서는 효과 없음)
        # 이 컴포넌트는 HTML <basefont> 태그로 렌더링되지만,
        # 이 태그가 폐기되었기 때문에 실제로 폰트 스타일을 설정하지 않습니다.
        html.Basefont(
            # 일반적으로 <basefont> 태그에 사용되는 속성 (color, size, face) 등은 
            # Dash 컴포넌트의 속성으로 전달할 수 있지만, 웹 표준을 따르지 않으므로 사용을 피해야 합니다.
            id='obsolete-basefont-component'
        ),
        
        html.H1("제목 텍스트입니다."),
        
        # 2. 올바른 폰트 스타일링 예시 (CSS 사용)
        html.P(
            "이 문단의 폰트 스타일은 Basefont가 아닌 CSS 속성으로 지정되었습니다.",
            style={
                'font-family': 'Arial, sans-serif', # 폰트 지정
                'font-size': '20px',               # 크기 지정
                'color': 'darkblue'                # 색상 지정
            }
        ),
        
        html.P("폰트 스타일링은 항상 인라인 스타일이나 외부 CSS 파일을 사용하세요.")
    ]
)

if __name__ == '__main__':
    app.run(debug=True)
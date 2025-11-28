# HTML 문서 내에서 단락(Paragraph) 텍스트를 정의하는 데 사용되는 가장 기본적인 블록 레벨(Block-level) 요소입니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H2("html.P 컴포넌트 시연 (텍스트 단락)"),

    # 🌟 html.P 사용 예시 1: 기본적인 텍스트 단락 🌟
    html.P(
        "Dash는 Python으로 인터랙티브한 웹 애플리케이션을 만들 수 있도록 도와주는 강력한 프레임워크입니다. "
        "데이터 분석가가 웹 개발 경험 없이도 동적인 대시보드를 구축할 수 있게 합니다.",
        id='paragraph-one'
    ),
    
    # 🌟 html.P 사용 예시 2: 인라인 요소 포함 🌟
    html.P([
        "이 단락에는 ",
        html.Strong("매우 중요한 내용"), # 인라인 요소 (Strong)
        "이 포함되어 있습니다. ",
        html.Br(), # 강제 줄 바꿈 (Line Break)
        "또한, 이 단락은 ",
        html.Code("html.Div"), # 인라인 요소 (Code)
        "와는 달리 자체적인 수직 마진을 가집니다."
    ], id='paragraph-two'),
    
    html.P(
        "마지막 단락입니다. 각 P 태그 사이에 자동으로 간격이 생겨서 가독성이 높아집니다."
    )
])

if __name__ == '__main__':
    app.run(debug=True)
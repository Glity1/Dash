# 미리 서식이 지정된 텍스트(Preformatted Text)**를 표시하는 데 사용됩니다. 
# 이 태그 내부의 텍스트는 브라우저가 일반적인 HTML 렌더링 규칙을 무시하고, 입력된 그대로 표시하도록 지시합니다.

from dash import Dash, html

app = Dash(__name__)

# 표시할 코드 또는 텍스트
CODE_SNIPPET = """

def calculate_sum(a, b):
    
    # 두 숫자의 합계를 계산
    
    result = a + b
    
    return result

print(calculate_sum(5, 10))  # 출력: 15

"""

app.layout = html.Div([

    html.H2("html.Pre 컴포넌트 시연 (코드 블록)"),

    html.P("아래 Python 코드는 <pre> 태그 덕분에 들여쓰기와 줄 바꿈이 유지됩니다."),

    html.Pre(
        children=[
            html.Code(
                CODE_SNIPPET,
                id='code-snippet-content'
            )
        ],
        style={
            'backgroundColor': '#f7f7f7', # 배경색
            'padding': '15px',
            'border': '1px solid #ddd',
            'overflowX': 'auto' # 내용이 길어지면 수평 스크롤바 생성
        },
        id='pre-container'
    ),
    
    html.P("코드는 고정폭 글꼴로 표시되며, 모든 공백이 보존됩니다.")
])

if __name__ == '__main__':
    app.run(debug=True)
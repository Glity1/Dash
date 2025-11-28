# 인용문을 표시

import dash
from dash import html

app = dash.Dash(__name__)

app.layout = html.Div(
    style={'maxWidth': '600px', 'margin': '50px auto'},
    children=[
        html.H3("html.Blockquote 컴포넌트 예제"),
        
        html.P("다음은 유명한 명언을 인용한 것입니다. Blockquote 태그가 텍스트를 들여쓰기하여 표시합니다."),
        
        # Blockquote 컴포넌트 시작
        html.Blockquote(
            # cite 속성을 사용하여 인용 출처의 URL을 지정 (시각적으로는 표시되지 않음)
            cite="https://en.wikipedia.org/wiki/Albert_Einstein", 
            
            children=[
                # 인용문 내용 (일반적으로 P 태그 안에 넣음)
                html.P(
                    "상상력은 지식보다 중요합니다. 지식은 한정되어 있지만, 상상력은 온 세상을 포용합니다.",
                    style={'fontStyle': 'italic', 'fontSize': '1.1em'}
                ),
                
                # 출처/저자를 명시하기 위해 figcaption과 cite를 사용 (권장)
                html.Figcaption(
                    [
                        "— ",
                        html.Cite("알버트 아인슈타인 (Albert Einstein)")
                    ]
                )
            ]
        ),
        
        html.P("인용문이 끝났으며, 이제 일반적인 문서의 흐름으로 돌아옵니다.")
    ]
)

if __name__ == '__main__':
    app.run(debug=True)
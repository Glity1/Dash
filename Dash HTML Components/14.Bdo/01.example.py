# 이 컴포넌트는 텍스트 방향을 강제로 뒤집는 용도로 사용되기 때문에, 매우 드물게 사용되어야 하며, 꼭 필요한 경우가 아니면 권장되지 않습니다

import dash
from dash import html

app = dash.Dash(__name__)

# Base Style for context
base_style = {'border': '1px solid #ccc', 'padding': '10px', 'margin-bottom': '10px'}

app.layout = html.Div(
    style={'maxWidth': '600px', 'margin': '50px auto'},
    children=[
        html.H3("html.Bdo (Bi-Directional Override) 예제"),
        
        # 1. Bdo를 사용하지 않은 일반적인 텍스트 (기본 LTR)
        html.Div(
            style=base_style,
            children=[
                html.B("1. 기본 텍스트 (LTR): "),
                html.Span("Dash HTML Components는 강력합니다.")
            ]
        ),
        
        # 2. Bdo를 사용하여 텍스트 방향을 RTL로 강제 오버라이드
        # 결과: 텍스트의 순서가 완전히 뒤집혀서 표시됩니다.
        html.Div(
            style=base_style,
            children=[
                html.B("2. Bdo (dir='rtl') 사용: "),
                html.Bdo(
                    # dir='rtl'을 지정하여 텍스트를 오른쪽에서 왼쪽으로 강제 정렬
                    "Dash HTML Components는 강력합니다.",
                    dir='rtl',
                    style={'background-color': '#fff3e0', 'font-size': '1.1em'}
                )
            ]
        ),
        
        # 3. Bdo를 사용하여 텍스트 방향을 LTR로 강제 오버라이드
        # 이미 LTR 환경이므로 변화가 없어야 하지만, 명시적으로 강제 설정합니다.
        html.Div(
            style=base_style,
            children=[
                html.B("3. Bdo (dir='ltr') 사용: "),
                html.Bdo(
                    "This text is forced to be LTR.",
                    dir='ltr',
                    style={'background-color': '#e0f7ff', 'font-size': '1.1em'}
                )
            ]
        ),
        
        html.P(
            "dir='rtl'로 설정된 Bdo 내부의 텍스트는 글자 순서가 완전히 반전되어 표시됩니다.",
            style={'margin-top': '20px', 'font-style': 'italic'}
        )
    ]
)

if __name__ == '__main__':
    app.run(debug=True)
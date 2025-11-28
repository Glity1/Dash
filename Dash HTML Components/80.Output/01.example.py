# 사용자 입력이나 계산의 **결과(Result)**를 표시하는 데 사용되는 시맨틱(Semantic) 요소입니다.

from dash import Dash, html, dcc, Input, Output

app = Dash(__name__)

# ID 정의
INPUT_A_ID = 'input-a'
INPUT_B_ID = 'input-b'
OUTPUT_ID = 'sum-output'

app.layout = html.Div([

    html.H2("html.Output 컴포넌트 시연 (실시간 계산)"),

    html.P("두 숫자를 입력하면 실시간으로 합계를 계산합니다."),

    html.Div([
        html.Label("숫자 A: "),
        dcc.Input(
            id=INPUT_A_ID, 
            type='number', 
            value=10,
            style={'marginRight': '10px'}
        ),
        
        html.Label("숫자 B: "),
        dcc.Input(
            id=INPUT_B_ID, 
            type='number', 
            value=20
        ),
    ], style={'marginBottom': '20px'}),

    # 🌟 html.Output 사용 예시 🌟
    html.Div([
        html.Strong("합계: "),
        
        # Output 컴포넌트는 계산 결과를 표시할 영역입니다.
        html.Output(
            id=OUTPUT_ID, 
            
            # htmlFor 속성을 사용하여 이 결과가 input-a와 input-b에 의존함을 명시
            # 여러 ID는 공백으로 구분합니다.
            htmlFor=f"{INPUT_A_ID} {INPUT_B_ID}", 
            
            # 초기 값
            children="30", 
            
            style={'fontWeight': 'bold', 'color': '#2980B9', 'fontSize': '1.2em', 'marginLeft': '5px'}
        )
    ]),
    
    html.P([
        "👆 합계 결과는 ",
        html.Code("html.Output"), 
        " 태그로 표시되고 있습니다."
    ])
])


# 🎯 콜백: 입력 A와 B를 더하여 Output에 표시
@app.callback(
    Output(OUTPUT_ID, 'children'),
    [Input(INPUT_A_ID, 'value'),
     Input(INPUT_B_ID, 'value')]
)
def update_sum_output(a, b):
    # 입력이 None일 경우를 대비하여 0으로 대체
    a = a if a is not None else 0
    b = b if b is not None else 0
    
    return str(a + b)

if __name__ == '__main__':
    app.run(debug=True)
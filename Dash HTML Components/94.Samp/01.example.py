# 컴퓨터 프로그램이나 시스템의 **샘플 출력(Sample Output)**을 나타내는 데 사용되는 시맨틱(Semantic) 인라인 요소입니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([

    html.H2("html.Samp 컴포넌트 시연 (프로그램 출력)"),
    html.P("사용자 매뉴얼에서 명령 실행 결과를 보여주는 예시입니다."),

    html.Div([
        
        html.P([
            "터미널에 다음 명령어를 입력하세요: ",
            # 1. 사용자 입력 (Kbd)
            html.Kbd("ls -l /nonexistent/path"),
        ], style={'marginBottom': '5px'}),
        
        html.P([
            "그러면 시스템은 다음 메시지를 출력할 것입니다: ",
            # 2. 프로그램 출력 (Samp)
            html.Samp(
                "ls: cannot access '/nonexistent/path': No such file or directory"
            )
        ])
    ], style={'padding': '15px', 'border': '1px solid #ccc', 'backgroundColor': '#f0f0f0'}),
    
    html.Hr(),
    
    html.P([
        "또 다른 예시로, 성공 메시지는 다음과 같습니다: ",
        html.Samp("작업이 성공적으로 완료되었습니다.")
    ])
])

if __name__ == '__main__':
    app.run(debug=True)
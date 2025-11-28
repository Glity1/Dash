# 이 코드는 html.Textarea와 dcc.Textarea를 함께 사용해
# "설명은 고정(Textarea, readOnly) + 입력은 dcc.Textarea + 콜백으로 미리보기"를 구현한 예제입니다.
# 목적: html.Textarea는 정적인 설명/폼 레이아웃용, 실제 유저 입력 처리는 dcc.Textarea로
#       구현하는 실무적인 사용 패턴을 이해하는 데 있습니다.

from dash import Dash, html, dcc, Input, Output, callback

app = Dash(__name__)

app.layout = html.Div(
    style={"padding": "40px", "maxWidth": "700px"},
    children=[
        html.H3("예제 2: html.Textarea + dcc.Textarea 조합"),

        html.P("1) 아래 박스는 고정된 안내문 (html.Textarea, readOnly=True)입니다."),
        html.Textarea(
            children=(
                "보고서 메모 작성 가이드:\n"
                "- 분석 목적을 먼저 한 줄로 요약하세요.\n"
                "- 사용한 데이터와 기간을 적어주세요.\n"
                "- 주요 인사이트를 번호로 정리해 주세요.\n"
            ),
            readOnly="readonly",  # HTML 표준 속성 (읽기 전용):contentReference[oaicite:11]{index=11}
            rows=5,
            style={
                "width": "100%",
                "backgroundColor": "#f7f7f7",
                "padding": "8px",
            },
        ),

        html.Hr(),

        html.P("2) 여기에 실제 메모를 작성해 보세요. (dcc.Textarea)"),

        dcc.Textarea(
            id="report-memo",
            value="여기에 보고서 메모를 작성해 주세요.",
            style={
                "width": "100%",
                "height": 200,
            },
        ),

        html.Br(),
        html.H4("실시간 미리보기"),
        html.Div(
            id="report-memo-preview",
            style={
                "whiteSpace": "pre-line",  # 줄바꿈(\n)을 화면 줄바꿈으로 표시되게
                "border": "1px solid #ddd",
                "padding": "8px",
                "minHeight": "100px",
            },
        ),
    ],
)

# dcc.Textarea의 value를 읽어서 아래 미리보기 영역에 그대로 출력
@callback(
    Output("report-memo-preview", "children"),
    Input("report-memo", "value"),
)
def update_preview(text):
    # 사용자가 입력한 문자열을 그대로 반환 → Div의 children으로 표시
    return text

if __name__ == "__main__":
    app.run(debug=True)

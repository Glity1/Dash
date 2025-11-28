# 이 코드는 버튼 클릭 시 "마지막 업데이트 시간"을 현재 시각으로 갱신하면서,
# html.Time의 dateTime 속성(ISO 8601 형식)과 사람이 읽기 좋은 한국어 시간을 함께 업데이트하는 예제입니다.
# 목적: Time 컴포넌트를 콜백과 함께 사용해 동적으로 날짜/시간을 표시하는 실무 패턴을 보여줍니다.

from dash import Dash, html, dcc, Input, Output, callback
from datetime import datetime

app = Dash(__name__)

app.layout = html.Div(
    style={"padding": "40px", "fontFamily": "sans-serif"},
    children=[
        html.H3("예제 2: 마지막 업데이트 시간 표시"),

        html.Button(
            "마지막 업데이트 시간 갱신",
            id="update-time-btn",
            n_clicks=0,
            style={"marginBottom": "20px"},
        ),

        html.Div(
            id="last-updated-wrapper",
            children=[
                html.Span("마지막 업데이트: "),
                html.Time(
                    id="last-updated-time",
                    # 초기 값: 앱이 처음 로드될 때 기준
                    children="아직 업데이트되지 않음",
                    dateTime="",  # 아직 값 없음
                ),
            ],
        ),

        html.Br(),
        html.P(
            "※ Time 컴포넌트의 dateTime 속성은 ISO 8601 형식(예: 2025-11-28T15:30:00)을 사용하는 것이 좋습니다."
        ),
    ],
)

@callback(
    Output("last-updated-time", "children"),
    Output("last-updated-time", "dateTime"),
    Input("update-time-btn", "n_clicks"),
)
def update_last_updated(n_clicks):
    if n_clicks == 0:
        # 아직 버튼을 누르지 않았다면 초기 메시지 유지
        return "아직 업데이트되지 않음", ""

    # 현재 시각 구하기 (서버 기준)
    now = datetime.now()

    # 사람에게 보여줄 포맷 (예: 2025-11-28 15:30:05)
    human_text = now.strftime("%Y-%m-%d %H:%M:%S")

    # 기계가 읽을 ISO 8601 형식 (예: 2025-11-28T15:30:05)
    iso_text = now.strftime("%Y-%m-%dT%H:%M:%S")

    return human_text, iso_text

if __name__ == "__main__":
    app.run(debug=True)

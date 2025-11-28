# 이 코드는 html.Time을 사용해 "영업 시간"과 "이벤트 날짜"를
# 사람 눈에 보기 좋은 형식 + 기계가 읽기 좋은 형식(dateTime) 으로 동시에 표현하는 예제입니다.
# 목적: Time 컴포넌트의 기본 사용법과 dateTime 속성(ISO 8601 형식)을 이해하는 데 있습니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div(
    style={"padding": "40px", "fontFamily": "sans-serif"},
    children=[
        html.H3("예제 1: html.Time으로 날짜/시간 표시하기"),

        html.H4("1) 영업 시간 안내"),
        html.P([
            "우리 매장은 ",
            # 시간만 있는 경우: 10:00, 21:00
            html.Time("오전 10:00", dateTime="10:00"),
            " 부터 ",
            html.Time("밤 9:00", dateTime="21:00"),
            " (주중 기준) 까지 영업합니다.",
        ]),

        html.Hr(),

        html.H4("2) 이벤트 일정 안내"),
        html.P([
            "다음 고객 감사 이벤트는 ",
            # 날짜 + 시간: 2025-12-24 19:30
            html.Time(
                "2025년 12월 24일 저녁 7시 30분",
                dateTime="2025-12-24T19:30"
            ),
            " 에 진행될 예정입니다.",
        ]),

        html.P(
            "Tip: 개발자 도구(Elements 탭)를 열어보면, "
            "<time> 태그의 datetime 속성에 기계가 읽을 수 있는 형식으로 값이 들어가 있는 것을 볼 수 있습니다."
        ),
    ],
)

if __name__ == "__main__":
    app.run(debug=True)

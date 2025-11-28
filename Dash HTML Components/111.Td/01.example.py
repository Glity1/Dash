# 이 코드는 html.Td의 colSpan, rowSpan 속성을 사용해
# 가로/세로로 셀을 합쳐서 시간표 형태의 표를 만드는 예제입니다.
# 목적: colSpan, rowSpan의 실제 사용 모습을 눈으로 확인하고,
#       하나의 Td가 여러 열/행을 차지하도록 설정하는 방법을 익히는 데 있습니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div(
    style={"padding": "40px"},
    children=[
        html.H3("예제 2: colSpan / rowSpan으로 셀 병합하기"),
        html.Table(
            style={"borderCollapse": "collapse", "width": "60%"},
            children=[
                # (1) 헤더 행
                html.Thead(
                    html.Tr([
                        html.Th("시간"),
                        html.Th("월"),
                        html.Th("화"),
                        html.Th("수"),
                    ])
                ),

                # (2) 본문: 첫 번째 시간대 (1교시)
                html.Tbody([
                    html.Tr([
                        html.Td("1교시"),
                        html.Td("수학"),
                        # 화요일과 수요일 2칸을 합쳐서 영어 수업
                        html.Td("영어 (화+수)", colSpan=2),
                    ]),

                    # (3) 두 번째 시간대 (2교시)
                    html.Tr([
                        html.Td("2교시"),
                        # 월요일과 화요일 2칸을 합쳐서 과학 수업
                        html.Td("과학 (월+화)", colSpan=2),
                        html.Td("체육"),
                    ]),

                    # (4) 세 번째 시간대 (3~4교시 연속)
                    html.Tr([
                        # 3~4교시를 하나로 합쳐서 긴 실험 시간
                        html.Td("3~4교시", rowSpan=2),
                        html.Td("실험 (월요일)"),
                        html.Td("음악 (화요일)"),
                        html.Td("자율 (수요일)"),
                    ]),
                    html.Tr([
                        # 위에서 rowSpan=2로 했기 때문에,
                        # 여기에는 '시간' 칸이 없이 과목만 들어갑니다.
                        html.Td("실험 (월요일-2)"),
                        html.Td("음악 (화요일-2)"),
                        html.Td("독서 (수요일)"),
                    ]),
                ]),
            ],
        ),
    ],
)

if __name__ == "__main__":
    app.run(debug=True)

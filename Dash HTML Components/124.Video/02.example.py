# 이 코드는 dcc.Dropdown으로 선택한 항목에 따라
# html.Video 컴포넌트의 src를 동적으로 바꾸어 주는 예제입니다.
# 목적: Video도 다른 Dash 컴포넌트와 마찬가지로 콜백으로 속성을 업데이트할 수 있고,
#       여러 영상 중 하나를 선택해서 재생하는 UI 패턴을 연습하는 데 있습니다.

from dash import Dash, html, dcc, Input, Output, callback

app = Dash(__name__)

# 1. 선택 가능한 영상 목록 정의 (레이블 → 실제 파일 경로)
VIDEO_OPTIONS = {
    "인트로 영상": "/assets/intro.mp4",
    "1강: 기본 개념": "/assets/lesson1.mp4",
    "2강: 실습 예제": "/assets/lesson2.mp4",
}

app.layout = html.Div(
    style={"padding": "40px", "fontFamily": "sans-serif"},
    children=[
        html.H3("예제 2: 드롭다운으로 영상 선택하기"),

        html.P("보고 싶은 영상을 드롭다운에서 선택하면 아래 플레이어가 해당 영상을 재생합니다."),

        dcc.Dropdown(
            id="video-select",
            options=[{"label": label, "value": path} for label, path in VIDEO_OPTIONS.items()],
            value="/assets/intro.mp4",   # 초기 선택값
            clearable=False,
            style={"width": "300px", "marginBottom": "20px"},
        ),

        html.Video(
            id="dynamic-video",
            src="/assets/intro.mp4",
            controls=True,
            style={"width": "600px", "border": "1px solid #ccc"},
        ),

        html.Div(id="video-info", style={"marginTop": "10px", "color": "#555"}),
    ],
)

# 2. 콜백: 드롭다운 값 → Video src 업데이트
@callback(
    Output("dynamic-video", "src"),
    Output("video-info", "children"),
    Input("video-select", "value"),
)
def change_video_src(selected_src):
    # selected_src는 "/assets/..." 형태의 문자열
    # 설명 텍스트용으로 라벨도 찾아봄
    label = None
    for k, v in VIDEO_OPTIONS.items():
        if v == selected_src:
            label = k
            break

    if label is None:
        label = "선택된 영상"

    info_text = f"현재 재생 중: {label} ({selected_src})"
    return selected_src, info_text

if __name__ == "__main__":
    app.run(debug=True)

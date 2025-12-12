# html.Video는 HTML의 <video> 태그를 그대로 감싼 컴포넌트라서,
# 웹 페이지 안에 비디오 플레이어를 넣을 때 쓰는 요소예요. 
# Dash에서는 Python 코드 한 줄로 영상 플레이어를 만들 수 있게 해줍니다.

# 이 코드는 Dash의 html.Video를 사용해
# assets 폴더에 있는 mp4 파일을 재생하는 기본 비디오 플레이어를 만드는 예제입니다.
# 목적: Video 컴포넌트의 주요 속성(src, controls, poster, loop, muted 등)을
#       가장 단순한 형태로 익히고, /assets 경로와의 관계를 이해하는 데 있습니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div(
    style={"padding": "40px", "fontFamily": "sans-serif"},
    children=[
        html.H3("예제 1: 기본 비디오 플레이어 (html.Video + assets 폴더)"),

        html.P("아래 비디오는 assets/sample_video.mp4 파일을 재생합니다."),

        html.Video(
            id="basic-video",
            src="/assets/sample_video.mp4",   # /assets/ 폴더의 파일을 그대로 경로로 사용
            controls=True,                    # 재생/일시정지 등 컨트롤 표시
            loop=True,                        # 끝나면 자동 반복
            muted=False,                      # 소리 ON (자동재생을 쓰면 보통 True로 둡니다)
            poster="/assets/sample_poster.png",  # 재생 전 보여줄 이미지 (선택)
            preload="metadata",               # 메타데이터만 미리 로드
            style={
                "width": "480px",
                "border": "1px solid #ccc",
                "borderRadius": "4px",
            },
        ),

        html.P(
            "Tip: YouTube 링크를 그대로 src에 넣으면 동작하지 않습니다. "
            "반드시 .mp4, .webm 같은 실제 영상 파일 URL을 사용해야 합니다."
        ),
    ],
)

if __name__ == "__main__":
    app.run(debug=True)

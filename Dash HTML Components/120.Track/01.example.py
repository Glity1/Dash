# <track> 태그는 <video> / <audio> 에 붙는 “자막·캡션·챕터” 트랙을 지정할 때 쓰입니다.

# 이 코드는 html.Video + html.Track을 사용해서
# 로컬 mp4 영상에 한국어 자막(WebVTT)을 추가하는 최소 예제입니다.
# 목적: Track 컴포넌트의 기본 속성(src, kind, srcLang, default, label)을 이해하고,
#       실제로 자막이 영상 위에 표시되는 모습을 확인하는 데 있습니다.

from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div(
    style={"padding": "40px", "fontFamily": "sans-serif"},
    children=[
        html.H3("예제 1: html.Track으로 한국어 자막 붙이기"),

        html.P("assets/sample_video.mp4 영상에 sample_ko.vtt 자막을 붙입니다."),

        html.Video(
            id="video-with-korean-sub",
            controls=True,           # 재생/일시정지 버튼 표시
            src="/assets/sample_video.mp4",  # Dash는 /assets/ 폴더를 자동 서빙
            style={"width": "480px", "border": "1px solid #ccc"},
            children=[
                html.Track(
                    # 기본 자막 트랙
                    default=True,        # 이 트랙을 기본으로 활성화
                    kind="subtitles",    # 자막(subtitles) 트랙
                    src="/assets/sample_ko.vtt",  # VTT 파일 경로
                    srcLang="ko",        # 언어 코드 (Korean)
                    label="한국어 자막",   # 브라우저 자막 메뉴에 표시될 이름
                )
            ],
        ),

        html.P(
            "※ 브라우저의 자막/캡션 메뉴에서 '한국어 자막'을 선택하면 "
            "sample_ko.vtt 내용이 영상 위에 표시됩니다."
        ),
    ],
)

if __name__ == "__main__":
    app.run(debug=True)

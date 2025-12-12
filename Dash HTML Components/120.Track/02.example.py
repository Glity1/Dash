# 이 코드는 html.Track의 속성(src, srcLang, label)을 Dash 콜백으로 동적으로 바꾸어,
# 드롭다운에서 선택한 언어(한국어/영어)에 맞게 자막 파일(.vtt)을 교체하는 예제입니다.
# 목적: Track 컴포넌트도 다른 Dash 컴포넌트처럼 콜백으로 속성을 업데이트할 수 있다는 점과,
#       kind, src, srcLang, label이 실무에서 어떻게 사용되는지 보여주는 것입니다.

from dash import Dash, html, dcc, Input, Output, callback

app = Dash(__name__)

app.layout = html.Div(
    style={"padding": "40px", "fontFamily": "sans-serif"},
    children=[
        html.H3("예제 2: 드롭다운으로 자막 언어 바꾸기 (html.Track 동적 업데이트)"),

        html.P("언어를 선택하면 영상 자막 트랙이 해당 언어로 바뀝니다."),

        dcc.Dropdown(
            id="subtitle-lang-dropdown",
            options=[
                {"label": "한국어", "value": "ko"},
                {"label": "English", "value": "en"},
            ],
            value="ko",
            clearable=False,
            style={"width": "200px", "marginBottom": "20px"},
        ),

        html.Video(
            id="video-with-multi-sub",
            controls=True,
            src="/assets/sample_video.mp4",
            style={"width": "480px", "border": "1px solid #ccc"},
            # Track은 children에 하나만 두고, 콜백에서 속성을 교체
            children=[
                html.Track(
                    id="subtitle-track",
                    default=True,
                    kind="subtitles",
                    src="/assets/sample_ko.vtt",
                    srcLang="ko",
                    label="한국어",
                )
            ],
        ),

        html.Div(id="subtitle-info", style={"marginTop": "10px"}),
    ],
)

@callback(
    Output("subtitle-track", "src"),
    Output("subtitle-track", "srcLang"),
    Output("subtitle-track", "label"),
    Output("subtitle-info", "children"),
    Input("subtitle-lang-dropdown", "value"),
)
def update_subtitle_track(lang):
    """선택된 언어에 따라 Track의 src, srcLang, label을 교체"""

    if lang == "ko":
        src = "/assets/sample_ko.vtt"
        src_lang = "ko"
        label = "한국어"
        text = "현재 자막 언어: 한국어 (sample_ko.vtt)"
    else:
        src = "/assets/sample_en.vtt"
        src_lang = "en"
        label = "English"
        text = "현재 자막 언어: English (sample_en.vtt)"

    return src, src_lang, label, text

if __name__ == "__main__":
    app.run(debug=True)

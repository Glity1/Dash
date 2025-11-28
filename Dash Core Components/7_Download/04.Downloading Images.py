from dash import Dash, dcc, html, Input, Output, callback
import os

app = Dash(__name__)
app.layout = html.Div([
    html.Button("Download Image", id="btn_image"),
    dcc.Download(id="download-image")
])


@callback(
    Output("download-image", "data"),
    Input("btn_image", "n_clicks"),
    prevent_initial_call=True,
)
def func(n_clicks):
    # 이 .py 파일이 있는 폴더 절대 경로
    here = os.path.dirname(os.path.abspath(__file__))
    # 그 안의 assets/123.png로 경로 합치기
    file_path = os.path.join(here, "assets", "123.png")
    return dcc.send_file(file_path)


if __name__ == "__main__":
    app.run(debug=True)

from dash import Dash, html, dcc

app = Dash(__name__)

app.layout = dcc.RangeSlider(
    min=0, max=20, step=1, value=[5, 15], id='my-range-slider')

if __name__ == '__main__':
    app.run(debug=True)
    
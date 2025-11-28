from dash import Dash, dcc, html

app = Dash()

app.layout = dcc.RangeSlider(0, 30, value=[1, 3, 4, 5, 12, 17])


if __name__ == '__main__':
    app.run(debug=True)
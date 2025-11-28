from dash import Dash, dcc, html

app = Dash()

app.layout = dcc.RangeSlider(0, 20, marks=None, value=[5, 15])


if __name__ == '__main__':
    app.run(debug=True)

    
from dash import Dash, dcc, html

app = Dash()

app.layout = dcc.RangeSlider(0, 30, value=[8, 10, 15, 17, 20], pushable=2)

if __name__ == '__main__':
    app.run(debug=True)
from dash import Dash, dcc, html

app = Dash()

app.layout = dcc.RangeSlider(0, 30, value=[10, 15], allowCross=False)

if __name__ == '__main__':
    app.run(debug=True)
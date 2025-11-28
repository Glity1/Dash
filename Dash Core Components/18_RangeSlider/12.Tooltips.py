from dash import Dash, dcc, html

app = Dash()

app.layout = dcc.RangeSlider(0, 30, value=[10, 15],
                tooltip={"placement": "bottom", "always_visible": True})

if __name__ == '__main__':
    app.run(debug=True)

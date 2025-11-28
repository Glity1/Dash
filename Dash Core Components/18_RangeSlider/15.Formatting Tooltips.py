from dash import Dash, dcc, html

app = Dash()
app.layout = dcc.RangeSlider(0, 30,
    value=[5, 15],
    marks=None,
    tooltip={
        "always_visible": True,
        "template": "$ {value}"
    },
),

if __name__ == '__main__':
    app.run(debug=True)
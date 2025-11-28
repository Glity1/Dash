from dash import Dash, dcc, html

app = Dash()

app.layout = dcc.Slider(0, 10,
    1,
    value=5,
    marks=None,
    tooltip={
        "always_visible": True,
        "template": "$ {value}"
    },
),

if __name__ == '__main__':
    app.run(debug=True)
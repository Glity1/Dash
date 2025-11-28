from dash import Dash, html, dcc, Input, Output, callback

app = Dash()

app.layout = html.Div([dcc.RangeSlider(
        min=0,
        max=10,
        step=None,
        marks={
            0: '0°F',
            3: '3°F',
            5: '5°F',
            7.65: '7.65°F',
            10: '10°F'
        },
        value=[3, 7.65]
    )
])
if __name__ == '__main__':
    app.run(debug=True)

from dash import Dash, dcc, html, Input, Output,callback

app = Dash()

app.layout = html.Div([

    dcc.Dropdown(
        [
            {
                "label": html.Span(['Montreal'], style={'color': 'Gold', 'font-size': 20}),
                "value": "MTL",
                "search": "Montreal"
            },
            {
                "label": html.Span(['New York City'], style={'color': 'MediumTurqoise', 'font-size': 20}),
                "value": "NYC",
                "search": "New York City"
            },
            {
                "label": html.Span(['London'], style={'color': 'LightGreen', 'font-size': 20}),
                "value": "LON",
                "search": "London"
            },
        ], value='Montreal',
    )
])

if __name__ == '__main__':
    app.run(debug=True)
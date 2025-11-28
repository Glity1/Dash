from dash import Dash, dcc, html, Input, Output,callback

app = Dash(__name__)

app.layout = html.Div([
    dcc.Dropdown(
        [
            {
                "label": html.Span(['Montreal'], style={'color': 'Gold', 'font-size': 20}),
                "value": "Montreal",
            },
            {
                "label": html.Span(['NYC'], style={'color': 'MediumTurqoise', 'font-size': 20}),
                "value": "NYC",
            },
            {
                "label": html.Span(['London'], style={'color': 'LightGreen', 'font-size': 20}),
                "value": "London",
            },
        ], value='Montreal'
    )
])

if __name__ == '__main__':
    app.run(debug=True)
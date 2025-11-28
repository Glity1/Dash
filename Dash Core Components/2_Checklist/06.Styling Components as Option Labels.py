from dash import Dash, dcc, html

app = Dash()

app.layout = html.Div([
        dcc.Checklist(
            [
                {
                    "label": html.Div(['Montreal'], style={'color': 'Gold', 'font-size': 20}),
                    "value": "Montreal",
                },
                {
                    "label": html.Div(['NYC'], style={'color': 'MediumTurqoise', 'font-size': 20}),
                    "value": "NYC",
                },
                {
                    "label": html.Div(['London'], style={'color': 'LightGreen', 'font-size': 20}),
                    "value": "London",
                },
            ], value=['Montreal'],
            labelStyle={"display": "flex", "align-items": "center"},
        )
])

if __name__ == '__main__':
    app.run(debug=True)
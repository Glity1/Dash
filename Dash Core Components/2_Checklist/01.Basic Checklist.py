from dash import Dash, html, dcc

app = Dash()

app.layout = html.Div([

    dcc.Checklist(
        ['New York City', 'Montréal', 'San Francisco'],
        ['New York City', 'Montréal']
    )
])

if __name__ == '__main__':
    app.run(debug=True)
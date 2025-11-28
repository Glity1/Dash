from dash import Dash, dcc, html, Input, Output,callback

app = Dash()

app.layout = html.Div([
    dcc.Dropdown(
        ['New York City', 'Montreal', 'Paris', 'London', 'Amsterdam', 'Berlin', 'Rome'],
        'Paris', id='height-example-dropdown', maxHeight=300
    )
])

if __name__ == '__main__':
    app.run(debug=True)
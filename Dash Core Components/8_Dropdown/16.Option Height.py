from dash import Dash, dcc, html, Input, Output,callback

app = Dash()

app.layout = html.Div([
        dcc.Dropdown(
            ['New York City', 'Montreal', 'Paris', 'London', 'Amsterdam', 'Berlin', 'Rome'],
            'Paris', id='option-height-example-dropdown', optionHeight=50
        )
])

if __name__ == '__main__':
    app.run(debug=True)
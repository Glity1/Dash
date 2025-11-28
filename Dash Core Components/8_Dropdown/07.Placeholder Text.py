from dash import Dash, dcc, html, Input, Output,callback

app = Dash()
app.layout = html.Div([
    dcc.Dropdown(['NYC', 'MTL', 'SF'], placeholder="city", id='close-on-select-dropdown', multi=True, closeOnSelect=False),
    html.Div(id='close-on-select-output')
])

@callback(
    Output('close-on-select-output', 'children'),
    Input('close-on-select-dropdown', 'value')
)
def update_output(value):
    return f'You have selected {value}'


if __name__ == '__main__':
    app.run(debug=True)
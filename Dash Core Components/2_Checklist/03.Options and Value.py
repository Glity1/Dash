from dash import Dash, html, dcc

app = Dash()

app.layout = html.Div([
    # dcc.Checklist(
    #     ['New York City', 'Montréal', 'San Francisco'],
    #     ['Montréal'],
    # ),
    # dcc.Checklist(
    # options=['New York City', 'Montreal', 'San Francisco'],
    # value=['San Francisco']
    # ),
    # dcc.Checklist(
    # options=[
    #    {'label': 'New York City', 'value': 'New York City'},
    #    {'label': 'Montreal', 'value': 'Montreal'},
    #    {'label': 'San Francisco', 'value': 'San Francisco'},
    #     ],
    # value=['Montreal']
    # ),
    # dcc.Checklist(
    # options={
    #     'New York City': 'New York City',
    #     'Montreal': 'Montreal',
    #     'San Francisco': 'San Francisco'
    #         },
    # value=['Montreal']
    # ),
    # dcc.Checklist(
    # options=[
    #     {'label': 'New York City', 'value': 'NYC'},
    #     {'label': 'Montreal', 'value': 'MTL'},
    #     {'label': 'San Francisco', 'value': 'SF'},
    # ],
    # value=['MTL']
    # ),
    dcc.Checklist(
    options={
            'NYC': 'New York City',
            'MTL': 'Montreal',
            'SF': 'San Francisco'
    },
    value=['SF']
    ),
])

if __name__ == '__main__':
    app.run(debug=True)
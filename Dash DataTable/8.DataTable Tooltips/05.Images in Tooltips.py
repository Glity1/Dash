from dash import Dash, dash_table
import dash

app = Dash()

app.layout = dash_table.DataTable(
    data=[
        {'shop': 'Bakersfield', 'sales': 4, 'goal': 10},
        {'shop': 'Berkeley', 'sales': 10, 'goal': 1},
        {'shop': 'Big Bear Lake', 'sales': 5, 'goal': 4}
    ],
    columns=[
        {'id': 'shop', 'name': 'Store Location'},
        {'id': 'sales', 'name': 'Sales Revenue'},
        {'id': 'goal', 'name': 'Revenue Goal'},
    ],
    tooltip_data=[
        {
            'shop': {
                'value': 'Location at Bakersfield\n\n![Bakersfield]({})'.format(
                    dash.get_relative_path('/assets/images/table/bakersfield.jpg')
                ),
                'type': 'markdown'
            }
        },
        {
            'shop': {
                'value': 'Location at Berkeley\n\n![Berkeley]({})'.format(
                    dash.get_relative_path('/assets/images/table/berkeley.jpg')
                ),
                'type': 'markdown'
            }
        },
        {
            'shop': {
                'value': 'Location at Big Bear Lake\n\n![Big Bear Lake](https://upload.wikimedia.org/wikipedia/commons/thumb/d/d9/Big_Bear_Valley%2C_California.jpg/1200px-Big_Bear_Valley%2C_California.jpg)',
                'type': 'markdown'
            }
        },
    ],

    # Style headers with a dotted underline to indicate a tooltip
    style_data_conditional=[{
        'if': {'column_id': 'shop'},
        'textDecoration': 'underline',
        'textDecorationStyle': 'dotted',
    }],

    tooltip_delay=0,
    tooltip_duration=None
)


if __name__ == '__main__':
    app.run(debug=True)

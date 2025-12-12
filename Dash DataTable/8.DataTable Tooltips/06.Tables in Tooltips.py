from dash import Dash, dash_table

app = Dash()

markdown_table = """
| City       | Value     | Return     |
| :------------- | :----------: | -----------: |
|  Montreal   | 41,531    | 431.245 |
| Seattle   | 53,153 | 12.431 |
"""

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
    tooltip={
        c: {'value': markdown_table, 'type': 'markdown'}
        for c in ['shop', 'sales', 'goal']
    },
    tooltip_delay=0,
    tooltip_duration=None
)


if __name__ == '__main__':
    app.run(debug=True)

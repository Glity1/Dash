from dash import Dash, dash_table
from dash.dash_table.Format import Format, Group

app = Dash()

columns = [
    dict(id='a', name='No groups', type='numeric', format=Format()),
    dict(id='a', name='Groups of 3', type='numeric', format=Format().group(True)),
    dict(id='a', name='Groups of 4', type='numeric', format=Format(group=True, groups=[4])),
    dict(id='a', name='Groups of 2,3,2', type='numeric', format=Format(group=Group.yes).groups([2, 3, 2]))
]

values = [123, 123, 1234, 12345, 123456789]

app.layout = dash_table.DataTable(
    columns=columns,
    data=[dict(a=value) for value in values]
)

if __name__ == '__main__':
    app.run(debug=True)

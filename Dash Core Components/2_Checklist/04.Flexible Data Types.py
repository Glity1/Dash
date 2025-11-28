from dash import Dash, html, dcc
from plotly.express import data

app = Dash()

df = data.medals_long()

app.layout = html.Div([
    # dcc.Checklist(df.columns, df.columns[0:2].values)
    dcc.Checklist(df.nation.unique(), df.nation.unique()[0:2])
])

if __name__ == '__main__':
    app.run(debug=True)


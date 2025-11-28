from dash import Dash, dcc
from plotly.express import data

df = data.medals_long()

app = Dash()

app.layout = dcc.RadioItems(df.columns, df.columns[0])

if __name__ == "__main__":
    app.run(debug=True)


# from dash import Dash, dcc
# from plotly.express import data

# df = data.medals_long()

# app = Dash()

# app.layout = dcc.RadioItems(df.nation.unique(),df.nation.unique()[1])

# if __name__ == "__main__":
#     app.run(debug=True)
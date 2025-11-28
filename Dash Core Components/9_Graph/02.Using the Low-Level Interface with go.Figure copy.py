from dash import Dash, dcc, html, Input, Output,callback
import plotly.graph_objs as go

app = Dash(__name__)

fig = go.Figure(data=[go.Scatter(x=[1, 2, 3], y=[4, 1, 2])])

app.layout = html.Div([
    dcc.Graph(figure=fig)
])

if __name__ == '__main__':
    app.run(debug=True)
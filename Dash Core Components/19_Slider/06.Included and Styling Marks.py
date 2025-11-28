from dash import Dash, dcc, html

app = Dash()

# app.layout = dcc.Slider(0, 100, value=65,
#     marks={
#         0: {'label': '0°C', 'style': {'color': '#77b0b1'}},
#         26: {'label': '26°C'},
#         37: {'label': '37°C'},
#         100: {'label': '100°C', 'style': {'color': '#f50'}}
#     }
# )


app.layout = dcc.Slider(0, 100, value=65,
    marks={
        0: {'label': '0°C', 'style': {'color': '#77b0b1'}},
        26: {'label': '26°C'},
        37: {'label': '37°C'},
        100: {'label': '100°C', 'style': {'color': '#f50'}}
    },
    included=False
)

if __name__ == '__main__':
    app.run(debug=True)
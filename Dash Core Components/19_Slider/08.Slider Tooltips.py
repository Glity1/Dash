from dash import Dash, dcc, html

app = Dash()

app.layout = dcc.Slider(0, 10, 1, value=5, marks=None,
    tooltip={"placement": "bottom", "always_visible": True})

if __name__ == '__main__':
    app.run(debug=True)
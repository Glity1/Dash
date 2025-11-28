from dash import Dash, dcc, html

app = Dash()

app.layout = dcc.Slider(0, 100, 10, value=50,
           vertical=True,
           reverse=True,
           tooltip={"placement": "right", "always_visible": True})

if __name__ == '__main__':
    app.run(debug=True)

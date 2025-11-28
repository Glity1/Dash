from dash import Dash, dcc, html

app = Dash()

app.layout = dcc.Slider(
    0,
    10,
    step=None,
    marks={0: "0°F", 3: "3°F", 5: "5°F", 7.65: "7.65°F", 10: "10°F"},
    value=5,
    tooltip={"always_visible": True, "transform": "temperatureInCelsius"},
)

if __name__ == '__main__':
    app.run(debug=True)
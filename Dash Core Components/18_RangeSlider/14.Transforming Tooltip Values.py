# window.dccFunctions = window.dccFunctions || {};
# window.dccFunctions.temperatureInCelsius = function(value) {
#      return ((value - 32) * 5/9).toFixed(2);
# }

from dash import Dash, dcc, html
app = Dash()

app.layout = dcc.RangeSlider(
    0,
    10,
    value=[3, 7.65],
    marks={0: "0°F", 3: "3°F", 5: "5°F", 7.65: "7.65°F", 10: "10°F"},
    tooltip={"always_visible": True, "transform": "temperatureInCelsius"},
)

if __name__ == '__main__':
    app.run(debug=True)
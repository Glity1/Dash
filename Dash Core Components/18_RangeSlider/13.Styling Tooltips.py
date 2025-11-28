from dash import Dash, dcc, html

app = Dash()

app.layout = dcc.RangeSlider(0, 30,
    value=[5, 15],
    marks=None,
    tooltip={
        "placement": "bottom",
        "always_visible": True,
        "style": {"color": "LightSteelBlue", "fontSize": "20px"},
    },
),

if __name__ == '__main__':
    app.run(debug=True)
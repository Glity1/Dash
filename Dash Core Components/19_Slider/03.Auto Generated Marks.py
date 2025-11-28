from dash import Dash, dcc, html

app = Dash()

app.layout = dcc.Slider(0, 20)

if __name__ == '__main__':
    app.run(debug=True)
from dash import Dash, dcc, html

app = Dash()

app.layout = dcc.Slider(0, 20, 5, value=10, id='my-slider')
# dcc.Slider(min=0, max=20, step=5, value=10, id='my-slider')
# dcc.Slider(id='my-slider', value=10, min=0, max=20, step=5)
# dcc.Slider(min=0, max=20, step=5, value=10, id='my-slider')

if __name__ == '__main__':
    app.run(debug=True)
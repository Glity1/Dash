from dash import Dash, dcc

app = Dash()

app.layout = dcc.RadioItems(options=['New York City', 'Montreal','San Francisco'], value='Montreal', inline=True)

if __name__ == "__main__":
    app.run(debug=True)

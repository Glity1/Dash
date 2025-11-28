from dash import Dash, dcc

app = Dash()


app.layout = dcc.Markdown('''
    [Dash User Guide](/)
''')


if __name__ == '__main__':
    app.run(debug=True)

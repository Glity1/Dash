from dash import Dash, dcc
app = Dash()

app.layout = dcc.Markdown('''
    'This text will beiitalic*

    _This will also be titeralic

    **This text will be bold**

    __This will also be bold__

    _You **can** combine them_
''')

if __name__ == '__main__':
    app.run(debug=True)
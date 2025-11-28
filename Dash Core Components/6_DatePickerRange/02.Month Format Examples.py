from dash import Dash, dcc, html
from datetime import date

app = Dash(__name__)

app.layout = html.Div([
dcc.DatePickerRange(
    month_format='MMM Do, YY',
    end_date_placeholder_text='MMM Do, YY',
    start_date=date(2017, 6, 21)
)
])

if __name__ == '__main__':
    app.run(debug=True)
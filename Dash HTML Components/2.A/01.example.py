# 클릭 시 페이지 이동이 발생함.
from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div(
    style={
        'padding': '50px', 
        'fontFamily': 'Arial, sans-serif'
    },
    children=[
        html.H1("Dash HTML Components (html.A) 예제"),
        
        html.P("아래 링크를 클릭하여 Plotly 웹사이트를 방문하세요:"),
        
        html.A(
            'Plotly html.A',
            
            href='https://developer.mozilla.org/en-US/docs/Web/HTML/Element/a',
            
            target='_blank',
            
            style={
                'fontSize': '18px',
                'color': '#1E90FF', # Dodger Blue
                'fontWeight': 'bold',
                'textDecoration': 'underline'
            }
        ),
        
    ]
)

if __name__ == '__main__':
    app.run(debug=True)
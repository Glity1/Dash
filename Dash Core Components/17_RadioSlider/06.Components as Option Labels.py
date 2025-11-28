from dash import Dash, dcc, html

app = Dash(__name__)

app.layout = dcc.RadioItems(
        [
            {
                "label": [
                    html.Img(
                        src="/assets/images/language_icons/python_50px.svg", height=30
                    ),
                    html.Span("Python", style={"font-size": 15, "padding-left": 10}),
                ],
                "value": "Python",
            },
            {
                "label": [
                    html.Img(src="/assets/images/language_icons/julia_50px.svg", height=30),
                    html.Span("Julia", style={"font-size": 15, "padding-left": 10}),
                ],
                "value": "Julia",
            },
            {
                "label": [
                    html.Img(
                        src="/assets/images/language_icons/r-lang_50px.svg", height=30
                    ),
                    html.Span("R", style={"font-size": 15, "padding-left": 10}),
                ],
                "value": "R",
            },
        ],
        labelStyle={"display": "flex", "align-items": "center"},
    )

if __name__ == "__main__":
    app.run(debug=True)
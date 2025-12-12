from dash import Dash, dash_table
import pandas as pd
from collections import OrderedDict

data_election = OrderedDict(
    [
        (
            "Date",
            [
                "July 12th, 2013 - July 25th, 2013",
                "July 12th, 2013 - August 25th, 2013",
                "July 12th, 2014 - August 25th, 2014",
            ],
        ),
        (
            "Election Polling Organization",
            ["The New York Times", "Pew Research", "The Washington Post"],
        ),
        ("Rep", [1, -20, 3.512]),
        ("Dem", [10, 20, 30]),
        ("Ind", [2, 10924, 3912]),
        (
            "Region",
            [
                "Northern New York State to the Southern Appalachian Mountains",
                "Canada",
                "Southern Vermont",
            ],
        ),
    ]
)

df = pd.DataFrame(data_election)

app = Dash()

app.layout = dash_table.DataTable(
    data=df.to_dict('records'),
    columns=[{'id': c, 'name': c} for c in df.columns],

    tooltip_header={i: i for i in df.columns},

    # Style headers with a dotted underline to indicate a tooltip
    style_header={
        'textDecoration': 'underline',
        'textDecorationStyle': 'dotted',
    },

    # Overflow into ellipsis
    style_cell={
        'overflow': 'hidden',
        'textOverflow': 'ellipsis',
        'maxWidth': 0,
    },
    tooltip_delay=0,
    tooltip_duration=None
)


if __name__ == '__main__':
    app.run(debug=True)


# =========================================================================================================
# from dash import Dash, dash_table
# import pandas as pd
# from collections import OrderedDict

# data_election = OrderedDict(
#     [
#         (
#             "Date",
#             [
#                 "July 12th, 2013 - July 25th, 2013",
#                 "July 12th, 2013 - August 25th, 2013",
#                 "July 12th, 2014 - August 25th, 2014",
#             ],
#         ),
#         (
#             "Election Polling Organization",
#             ["The New York Times", "Pew Research", "The Washington Post"],
#         ),
#         ("Rep", [1, -20, 3.512]),
#         ("Dem", [10, 20, 30]),
#         ("Ind", [2, 10924, 3912]),
#         (
#             "Region",
#             [
#                 "Northern New York State to the Southern Appalachian Mountains",
#                 "Canada",
#                 "Southern Vermont",
#             ],
#         ),
#     ]
# )

# df = pd.DataFrame(data_election)

# app = Dash()

# app.layout = dash_table.DataTable(
#     data=df.to_dict('records'),
#     columns=[{'id': c, 'name': c} for c in df.columns],

#     tooltip_header={
#         'Rep': 'Republican',
#         'Dem': 'Democrat',
#         'Ind': 'Independent',
#     },

#     # Style headers with a dotted underline to indicate a tooltip
#     style_header_conditional=[{
#         'if': {'column_id': col},
#         'textDecoration': 'underline',
#         'textDecorationStyle': 'dotted',
#     } for col in ['Rep', 'Dem', 'Ind']],

#     # Overflow into ellipsis
#     style_cell={
#         'overflow': 'hidden',
#         'textOverflow': 'ellipsis',
#         'maxWidth': 0,
#     },
#     tooltip_delay=0,
#     tooltip_duration=None
# )


# if __name__ == '__main__':
#     app.run(debug=True)

# ==========================================================================
# from dash import Dash, dash_table

# app = Dash()

# app.layout = dash_table.DataTable(
#     columns=[
#         {"name": ["", "Year"], "id": "year"},
#         {"name": ["City", "Montreal"], "id": "montreal"},
#         {"name": ["City", "Toronto"], "id": "toronto"},
#         {"name": ["City", "Ottawa"], "id": "ottawa"},
#         {"name": ["City", "Vancouver"], "id": "vancouver"},
#         {"name": ["Climate", "Temperature"], "id": "temp"},
#         {"name": ["Climate", "Humidity"], "id": "humidity"},
#     ],
#     data=[{
#         "year": i, "montreal": i * 10, "toronto": i * 100,
#         "ottawa": i * -1, "vancouver": i * -10, "temp": i * -100,
#         "humidity": i * 5,
#     } for i in range(10)],
#     merge_duplicate_headers=True,

#     tooltip_header={
#         'year': ['', 'Year the measurement was taken'],
#         'montreal': ['Average Measurements Across City', 'Montreal, QC, Canada'],
#         'toronto': ['Average Measurements Across City', 'Toronto, ON, Canada'],
#         'ottawa': ['Average Measurements Across City', 'Ottawa, ON, Canada'],
#         'vancouver': ['Average Measurements Across City', 'Vancouver, BC, Canada'],
#         'temp': ['Average for a Year', 'Celcius'],
#         'humidity': ['Average for a Year', 'Percentage'],
#     },

#     style_header={
#         'textDecoration': 'underline',
#         'textDecorationStyle': 'dotted',
#     },
# )


# if __name__ == '__main__':
#     app.run(debug=True)

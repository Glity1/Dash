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

# ====================================================================================
# df = pd.DataFrame(data_election)

# app = Dash()

# app.layout = dash_table.DataTable(
#     data=df.to_dict('records'),
#     columns=[{'id': c, 'name': c} for c in df.columns],
#     tooltip_data=[
#         {
#             column: {'value': str(value), 'type': 'markdown'}
#             for column, value in row.items()
#         } for row in df.to_dict('records')
#     ],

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

# =========================================================================================================

# from dash import Dash, dash_table

# app = Dash()

# app.layout = dash_table.DataTable(
#     data=[
#         {'shop': 'Bakersfield', 'sales': 4, 'goal': 10},
#         {'shop': 'Berkeley', 'sales': 10, 'goal': 1},
#         {'shop': 'Big Bear Lake', 'sales': 5, 'goal': 4}
#     ],
#     columns=[
#         {'id': 'shop', 'name': 'Store Location'},
#         {'id': 'sales', 'name': 'Sales Revenue'},
#         {'id': 'goal', 'name': 'Revenue Goal'},
#     ],
#     tooltip_data=[
#         {
#             'shop': 'Location at Bakersfield',
#             'sales': '$4M in Revenue',
#             'goal': {'value': '6M **under** Goal', 'type': 'markdown'}
#         },
#         {
#             'shop': 'Location at Berkeley',
#             'sales': '$10M in Revenue',
#             'goal': {'value': '9M **over** Goal', 'type': 'markdown'}
#         },
#         {
#             'shop': 'Location at Big Bear Lake',
#             'sales': '$5M in Revenue',
#             'goal': {'value': '1M **over** Goal', 'type': 'markdown'}
#         },
#     ],
#     tooltip_delay=0,
#     tooltip_duration=None
# )

# if __name__ == '__main__':
#     app.run(debug=True)

# =========================================================================================================

# from dash import Dash, dash_table
# import pandas as pd

# app = Dash()

# df = pd.DataFrame({
#     'shop': ['Bakersfield', 'Berkely', 'Big Bear Lake'],
#     'sales': [3, 1, 5],
#     'goal': [10, 1, 4],
#     'address': [
#         '3000 Mall View Road, Suite 1107\n\nBakersfield, CA\n\n93306',
#         '2130 Center Street, Suite 102\n\nBerkeley, CA\n\n94704',
#         '652 Pine Knot Avenue\n\nBig Bear Lake, CA\n\n92315'
#     ]
# })
# app.layout = dash_table.DataTable(
#     data=df.to_dict('records'),
#     columns=[{'id': c, 'name': c} for c in ['shop', 'sales', 'goal']],
#     tooltip_data=[{
#         'shop': {'value': row['address'], 'type': 'markdown'},
#         'sales': {
#             'value': 'Sales were **{} {}** than the goal'.format(
#                 str(abs(row['goal'] - row['sales'])),
#                 'less' if row['goal'] > row['sales'] else 'more'
#             ),
#             'type': 'markdown'
#         },
#         'goal': 'Goal was {}'.format(
#             'not achieved' if row['goal'] > row['sales'] else 'achieved'
#         ),
#     } for row in df.to_dict('records')],

#     tooltip_delay=0,
#     tooltip_duration=None
# )

# if __name__ == '__main__':
#     app.run(debug=True)

# 줄바꿈 없이, 딱 한 줄만 보여주고 잘리는 부분은 “…” 처리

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
    style_cell={
        'overflow': 'hidden',          # 넘치는 부분 숨김
        'textOverflow': 'ellipsis',    # 넘치는 부분 … 으로 표시   // 그냥 잘라버리고 싶으면 clip
        'maxWidth': 0                  # 넘치는 부분 제한
    }
)

if __name__ == '__main__':
    app.run(debug=True)

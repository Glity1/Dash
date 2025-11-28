from dash import Dash, dcc, html, Input, Output, callback

app = Dash()

app.layout = html.Div([
    dcc.Tabs(
        id="tabs-with-classes",
        value='tab-2',
        parent_className='custom-tabs',
        className='custom-tabs-container',
        children=[
            dcc.Tab(
                label='Tab one',
                value='tab-1',
                className='custom-tab',
                selected_className='custom-tab--selected'
            ),
            dcc.Tab(
                label='Tab two',
                value='tab-2',
                className='custom-tab',
                selected_className='custom-tab--selected'
            ),
            dcc.Tab(
                label='Tab three, multiline',
                value='tab-3', className='custom-tab',
                selected_className='custom-tab--selected'
            ),
            dcc.Tab(
                label='Tab four',
                value='tab-4',
                className='custom-tab',
                selected_className='custom-tab--selected'
            ),
        ]),
    html.Div(id='tabs-content-classes')
])

@callback(Output('tabs-content-classes', 'children'),
              Input('tabs-with-classes', 'value'))
def render_content(tab):
    if tab == 'tab-1':
        return html.Div([
            html.H3('Tab content 1')
        ])
    elif tab == 'tab-2':
        return html.Div([
            html.H3('Tab content 2')
        ])
    elif tab == 'tab-3':
        return html.Div([
            html.H3('Tab content 3')
        ])
    elif tab == 'tab-4':
        return html.Div([
            html.H3('Tab content 4')
        ])

if __name__ == '__main__':
    app.run(debug=True)


# .custom-tabs-container {
#     width: 85%;
# }
# .custom-tabs {
#     border-top-left-radius: 3px;
#     background-color: #f9f9f9;
#     padding: 0px 24px;
#     border-bottom: 1px solid #d6d6d6;
# }

# .custom-tab {
#     color:#586069;
#     border-top-left-radius: 3px;
#     border-top-right-radius: 3px;
#     border-top: 3px solid transparent !important;
#     border-left: 0px !important;
#     border-right: 0px !important;
#     border-bottom: 0px !important;
#     background-color: #fafbfc;
#     padding: 12px !important;
#     font-family: "system-ui";
#     display: flex !important;
#     align-items: center;
#     justify-content: center;
# }
# .custom-tab--selected {
#     color: black;
#     box-shadow: 1px 1px 0px white;
#     border-left: 1px solid lightgrey !important;
#     border-right: 1px solid lightgrey !important;
#     border-top: 3px solid #e36209 !important;
# }
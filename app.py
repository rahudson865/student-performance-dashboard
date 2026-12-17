from dash import Dash, html, dcc, Input, Output
from analysis import load_data, FACTORS, overview, lifestyle, comparison
app=Dash(__name__,title='Student Performance Analytics')
df=load_data()
def graph(f): return dcc.Graph(figure=f,config={'displaylogo':False})
app.layout=html.Main([html.Header([html.P('DATA ANALYTICS / EDUCATION'),html.H1('Student Performance & Lifestyle'),html.P('Explore observed relationships between daily activities, stress, and GPA.')]),html.Div([html.Div([html.Small(k),html.H2(v)],className='metric') for k,v in [('Records',f'{len(df):,}'),('Mean GPA',f'{df.GPA.mean():.2f}'),('Mean study hours',f'{df.Study_Hours_Per_Day.mean():.2f}'),('Mean sleep hours',f'{df.Sleep_Hours_Per_Day.mean():.2f}')]],className='metrics'),dcc.Tabs(id='page',value='overview',children=[dcc.Tab(label='Executive overview',value='overview'),dcc.Tab(label='Lifestyle analysis',value='lifestyle'),dcc.Tab(label='Student segmentation',value='segment')]),html.Div([html.Label('Lifestyle factor'),dcc.Dropdown(id='factor',options=[{'label':k,'value':v} for k,v in FACTORS.items()],value=FACTORS['Study'],clearable=False),html.Label('GPA percentile cutoff'),dcc.Slider(id='percentile',min=50,max=90,step=5,value=75,marks={i:str(i) for i in range(50,91,10)})],className='controls'),html.Div(id='content'),html.Footer('Reese (Reezy) Hudson • Educational analysis • Associations do not establish causation. Dataset provenance unverified.')])
@app.callback(Output('content','children'),Input('page','value'),Input('factor','value'),Input('percentile','value'))
def render(page,factor,p):
    if page=='overview': return html.Div([graph(f) for f in overview(df)],className='charts')
    if page=='lifestyle': return html.Div([graph(f) for f in lifestyle(df,factor)],className='charts')
    f,c,n=comparison(df,p); return html.Div([html.P(f'GPA cutoff: {c:.2f} | At or above: {n.get("At or above cutoff",0)} | Below: {n.get("Below cutoff",0)}. Ties may enlarge the upper group.'),graph(f)])
if __name__=='__main__': app.run(debug=False,port=8050)

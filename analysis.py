from pathlib import Path
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
ROOT=Path(__file__).resolve().parent
FACTORS={'Study':'Study_Hours_Per_Day','Sleep':'Sleep_Hours_Per_Day','Social':'Social_Hours_Per_Day','Physical activity':'Physical_Activity_Hours_Per_Day','Extracurricular':'Extracurricular_Hours_Per_Day'}
COLS=list(FACTORS.values()); COLORS=['#365DA8','#70283F','#829ABF']
def load_data(path=ROOT/'data/student_lifestyle_dataset.csv'):
    df=pd.read_csv(path)
    required=['Student_ID',*COLS,'GPA','Stress_Level']
    if not set(required)<=set(df): raise ValueError('Missing required columns')
    if df[required].isna().any().any() or df.Student_ID.duplicated().any(): raise ValueError('Missing values or duplicate student IDs')
    if not np.isfinite(df[COLS+['GPA']]).all().all() or not df[COLS].apply(lambda x:x.between(0,24)).all().all() or not df.GPA.between(0,4).all(): raise ValueError('Invalid numeric values')
    if not df.Stress_Level.isin(['Low','Moderate','High']).all(): raise ValueError('Unknown stress category')
    return df

def bins(df,factor):
    g=df.groupby(pd.cut(df[factor],10),observed=True).GPA.agg(mean='mean',count='size').reset_index()
    g['hours']=g[factor].map(lambda x:float(x.mid)).astype(float)
    g['range']=g[factor].astype(str); return g

def segment(df,p=75):
    cutoff=df.GPA.quantile(p/100); return df.assign(Group=np.where(df.GPA>=cutoff,'At or above cutoff','Below cutoff')),cutoff

def style(fig):
    return fig.update_layout(template='plotly_white',font=dict(family='Arial',color='#101D35'),margin=dict(l=45,r=25,t=65,b=45),height=360,legend_title_text='')
def overview(df):
    a=px.histogram(df,x='GPA',nbins=25,title='GPA distribution',color_discrete_sequence=COLORS)
    b=px.bar(x=list(FACTORS),y=df[COLS].mean().tolist(),labels={'x':'Activity','y':'Mean hours/day'},title='Daily time allocation',color_discrete_sequence=COLORS)
    s=df.Stress_Level.value_counts().reindex(['Low','Moderate','High'],fill_value=0)
    c=px.bar(x=s.index,y=s.values,title='Stress distribution',labels={'x':'Stress level','y':'Records'},color_discrete_sequence=COLORS)
    return [style(f) for f in [a,b,c]]
def lifestyle(df,factor):
    g=bins(df,factor); g['supported_mean']=g['mean'].where(g['count']>=10)
    a=px.line(g,x='hours',y='supported_mean',markers=True,hover_data=['range','count'],title='Mean GPA by activity interval (n ≥ 10)',labels={'hours':'Hours/day','supported_mean':'Mean GPA'},color_discrete_sequence=COLORS)
    b=px.scatter(df,x=factor,y='GPA',opacity=.35,title='Individual observations',color_discrete_sequence=COLORS)
    corr=df[COLS+['GPA']].rename(columns={v:k for k,v in FACTORS.items()}).corr()
    c=go.Figure(go.Heatmap(z=corr.values,x=corr.columns,y=corr.index,zmin=-1,zmax=1,colorscale='RdBu',reversescale=True));c.update_layout(title='Pearson correlations')
    s=df.groupby('Stress_Level').agg(Sleep=('Sleep_Hours_Per_Day','mean'),GPA=('GPA','mean'),Count=('GPA','size')).reset_index()
    d=px.scatter(s,x='Sleep',y='GPA',size='Count',color='Stress_Level',text='Stress_Level',title='Sleep and GPA by stress group',color_discrete_sequence=COLORS)
    return [style(f) for f in [a,b,c,d]]
def comparison(df,p):
    s,cutoff=segment(df,p); g=s.groupby('Group')[COLS].mean().rename(columns={v:k for k,v in FACTORS.items()}).reset_index().melt(id_vars='Group',var_name='Activity',value_name='Hours/day')
    return style(px.bar(g,x='Activity',y='Hours/day',color='Group',barmode='group',title='Daily habits by GPA group',color_discrete_sequence=COLORS)),cutoff,s.Group.value_counts().to_dict()

import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import pandas as pd
import pytest
from analysis import *
@pytest.fixture
def sample():
    return pd.DataFrame({'Student_ID':range(20),'GPA':[2+i/10 for i in range(20)],'Stress_Level':['Low','High']*10,**{c:[i/2 for i in range(20)] for c in COLS}})
def test_segment(sample):
    s,c=segment(sample); assert c==pytest.approx(3.425); assert (s.Group=='At or above cutoff').sum()==5
def test_bins(sample): assert bins(sample,COLS[0])['count'].sum()==20
def test_load(sample,tmp_path):
    p=tmp_path/'x.csv';sample.to_csv(p,index=False);assert len(load_data(p))==20
    sample.loc[0,'GPA']=5;sample.to_csv(p,index=False)
    with pytest.raises(ValueError):load_data(p)
def test_figures(sample):
    assert len(overview(sample))==3;assert len(lifestyle(sample,COLS[0]))==4;assert comparison(sample,75)[2]['Below cutoff']==15

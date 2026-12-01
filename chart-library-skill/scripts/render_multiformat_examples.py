"""Regenerate four representative samples in every file format."""
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from chartlib import render, ChartRequest, render_workbook


def main():
    out=ROOT/'examples'/'multiformat';out.mkdir(parents=True,exist_ok=True)
    requests=[]
    for cid in ('c05','c06','c07','c13'):
        data=json.loads((ROOT/'examples'/(cid+'.json')).read_text(encoding='utf8'))
        style={'title':cid+' · editable multi-format example','dpi':180}
        for fmt in ('xlsx','png','svg','html'):
            render(cid,data,path=out/(cid+'.'+fmt),style=style,capacity=512)
        requests.append(ChartRequest(cid,data,style))
        print('PASS',cid,flush=True)
    render_workbook(requests,out/'multi_chart.xlsx',capacity=512)


if __name__=='__main__':main()

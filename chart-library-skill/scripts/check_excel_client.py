"""Windows-only acceptance; uses a separate hidden instance, no user workbooks."""
import json,pathlib,sys,time
import re,zipfile,xml.etree.ElementTree as ET
import win32com.client
source=pathlib.Path(sys.argv[1]);output=pathlib.Path(sys.argv[2]);results=[]
app=win32com.client.DispatchEx('Excel.Application')
try:
 app.Visible=False;app.DisplayAlerts=False
 for p in sorted(source.glob('c*.xlsx')):
  book=None
  try:
   with zipfile.ZipFile(p) as archive:
    chart_xml=[name for name in archive.namelist() if re.fullmatch(r'xl/charts/chart\d+\.xml',name)]
    expected_series=sum(sum(1 for node in ET.fromstring(archive.read(name)).iter() if node.tag=='{http://schemas.openxmlformats.org/drawingml/2006/chart}ser') for name in chart_xml)
   book=app.Workbooks.Open(str(p.resolve()),UpdateLinks=0,ReadOnly=True)
   app.CalculateFullRebuild()
   charts=[o.Chart for sheet in book.Worksheets for o in sheet.ChartObjects()]
   counts=[int(c.SeriesCollection().Count) for c in charts]
   assert len(charts)==len(chart_xml),'Excel discarded chart objects'
   assert all(n>0 for n in counts),'Excel discarded native series'
   assert sum(counts)==expected_series,'Excel changed the number of series'
   row={'file':p.name,'status':'PASS','client':'Excel '+str(app.Version),'charts':len(charts),'series':sum(counts),'expected_charts':len(chart_xml),'expected_series':expected_series,'note':'Worksheet approximation' if not charts else 'Opened and recalculated; chart and series counts retained'}
  except Exception as e:
   row={'file':p.name,'status':'FAIL','error':str(e)}
  finally:
   if book is not None:book.Close(SaveChanges=False)
  results.append(row); print(json.dumps(row,ensure_ascii=True),flush=True)
  output.write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf8')
finally:app.Quit()
if any(x['status']=='FAIL' for x in results):raise SystemExit(1)

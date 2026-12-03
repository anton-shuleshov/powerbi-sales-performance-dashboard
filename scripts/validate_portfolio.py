"""Read-only portfolio checks; no changes to historical reports or source data."""
import csv,json,re,shutil,tempfile,subprocess,sys
from pathlib import Path
from zipfile import ZipFile
ROOT=Path(__file__).resolve().parents[1]
def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))
def archive(path,required):
    with ZipFile(path) as z:
        assert z.testzip() is None, path.name
        assert all(k in z.namelist() for k in required), path.name
archive(ROOT/"Sales_Perfomance_Portfolio.pbix",["DataModel"])
for p in ["Data/CUSTOMERADDRESS.xlsx","Data/CUSTOMERS.xlsx","Data/DIVISION.xlsx","Data/REGION.xlsx","Data/SALESDATA.xlsx"]:
    archive(ROOT/p,["xl/workbook.xml","[Content_Types].xml"])
entry=read(ROOT/"Sales_Perfomance_Portfolio.pbip")
report=ROOT/entry["artifacts"][0]["report"]["path"]
if not report.is_dir():
    print("Documented limitation: incomplete legacy PBIP. Use the complete PBIX.")
print("PASS: archive integrity and applicable source-structure checks. No Desktop execution or data refresh is claimed.")

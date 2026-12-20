"""Protect the public publication boundary; allow formatted scholarly output."""
from pathlib import Path
from html.parser import HTMLParser
import json,re
root=Path(__file__).resolve().parents[1]
allowed_json={Path("assets/project-index.json")}
allowed_md={Path("README.md")}
private_extensions={".csv",".tsv",".r",".rmd",".rdata",".rds",".ipynb",".parquet",".zip",".tar",".gz",".tex",".bib",".npy",".npz",".sqlite",".db",".pkl",".docx",".xlsx"}
for p in root.rglob("*"):
    if not p.is_file() or ".git" in p.parts: continue
    rel=p.relative_to(root)
    assert p.suffix.lower() not in private_extensions, f"Private source/data extension: {rel}"
    if p.suffix.lower()==".json": assert rel in allowed_json, f"Unapproved JSON: {rel}"
    if p.suffix.lower()==".md": assert rel in allowed_md, f"Research Markdown: {rel}"
    if p.suffix.lower()==".py": assert rel.parts[0]=="scripts", f"Research Python: {rel}"
    if p.suffix.lower()==".pdf": assert rel in {Path("research-book/Applied_Statistical_Research_Dela_Akpalu.pdf"),Path("assets/dela_resume.pdf"),Path("assets/Dela_Akpalu_Resume.pdf"),Path("assets/Dela_Akpalu_Quantitative_Researcher_Resume.pdf")}, f"Unapproved PDF: {rel}"
records=json.loads((root/"assets/project-index.json").read_text())
assert records
for p in records:
    assert set(p)=={"slug","title","description","category","dataset","url","tags"}
for rel in ["index.html","projects/index.html"]:
    s=(root/rel).read_text()
    assert 'class="metric-pair"' not in s
    assert 'class="evidence-chart"' not in s
for p in root.rglob("*.html"):
    s=p.read_text()
    assert not re.search(r'href=["\'](?:/research-book/source/|/assets/[^"\']+/(?:metrics|manifest|RESULTS|FINANCIAL_RESULTS)\.)',s,re.I),p
    assert not re.search(r'href=["\']mailto:[^"\']*code%20request',s,re.I),p
    if p.parent.name=="projects":assert 'class="metric-pair"' not in s,p
s=(root/"projects/data-sources.html").read_text()
assert not re.search(r'href="https?://[^"]+(?:\.csv|\.zip|/blob/[a-f0-9]{40}/)',s,re.I)
print("Public-content boundary passed: no standalone research sources, raw metrics, provenance manifests or source-download links.")

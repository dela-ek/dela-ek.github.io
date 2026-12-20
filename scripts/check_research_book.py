"""Verify the research monograph is complete, linked and mathematically readable."""
from pathlib import Path
import json,re,xml.etree.ElementTree as ET
from html.parser import HTMLParser
root=Path(__file__).resolve().parents[1]
subjects=json.loads((root/'assets/project-index.json').read_text())
index=(root/'research-book/index.html').read_text()
sections=['abstract','research-questions','data-and-study-scope','modeling-and-identification-assumptions','mathematical-formulation-and-model-development','theoretical-justification-and-convergence','results-and-diagnostic-tests','sensitivity-analysis','discussion-and-conclusion','references']
assert subjects, "No research articles"
assert 'data-topic=' in index and 'id="preface"' in index
assert "from 15" not in index and "behind 15" not in index
assert index.count('class="article-entry"') == len(subjects)
sitemap=(root/'sitemap.xml').read_text()
for p in subjects:
    slug=p['slug']
    url=f'/research-book/{slug}.html'
    html=(root/url.lstrip('/')).read_text()
    body=html.split('<article class="chapter-text">',1)[1]
    actual=re.findall(r'<h2 id="([^"]+)"',body)
    assert actual==sections,(slug, actual)
    equations=len(re.findall(r'<math display="block"',body))
    assert equations>=3,(slug,equations)
    assert 'application/x-tex' in body
    assert '<figure>' in body and f'/assets/{slug}/' in body
    assert 'https://' in body.split('id="references"',1)[1]
    assert url in index and url in (root/p['url'].lstrip('/')).read_text()
    assert url in sitemap
    assert 'Chapter Markdown' not in html
    assert not re.search(r'Article \d+ of \d+',html)
    assert 'class="article-byline"' in html
    assert '/research-book/source/' not in html
    assert 'private source repository' in body
assert not (root/'research-book/source').exists()
assert not list((root/'assets').glob('*/*.md'))
assert not list((root/'assets').glob('*/metrics.json'))
assert not list((root/'assets').glob('*/manifest.json'))
for path in root.rglob('*.html'):
    public=path.read_text()
    assert not re.search(r'href="/(?:research-book/source/|assets/[^"]+/(?:RESULTS|FINANCIAL_RESULTS|gdp-benchmark-method)\.md|assets/[^"]+/(?:metrics|manifest)\.json)',public), path
assert '/research-book/' in (root/'index.html').read_text()
assert '/research-book/' in (root/'projects/index.html').read_text()
print(f'Verified {len(subjects)} complete research articles, mathematical notation, source references, study plots and cross-links.')

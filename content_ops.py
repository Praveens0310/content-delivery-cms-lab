"""Synthetic CMS content-delivery lab: bulk metadata updates, sanitisation
remediation, and migration of a trusted content collection.
Simulates Adobe CMS/Workfront/SharePoint-style workflows locally;
no enterprise system was used."""
import csv, json, re

def sanitise(html):
    html = re.sub(r'<script.*?</script>', '', html, flags=re.S|re.I)
    html = re.sub(r"""\son\w+=(?:"[^"]*"|'[^']*')""", '', html)
    # remediation: add alt text placeholder flag where missing
    html = re.sub(r'<img(?![^>]*alt=)([^>]*)>', r'<img alt="TODO: descriptive alt text"\1>', html)
    return html

def bulk_metadata(rows, field, value):
    out=[]
    for r in rows:
        r=dict(r); r[field]=value; r['status']='updated'; out.append(r)
    return out

def migrate(rows):
    return [{"title":r["title"],"slug":re.sub(r'[^a-z0-9]+','-',r["title"].lower()).strip('-'),
             "metadata":{"owner":r.get("owner",""),"tags":r.get("tags","").split(";")},
             "body":sanitise(r.get("body",""))} for r in rows]

def brand_check(html):
    issues=[]
    if re.search(r'<h1', html) and len(re.findall(r'<h1',html))>1: issues.append("multiple h1")
    if 'TODO: descriptive alt text' in html: issues.append("missing alt text")
    return issues

if __name__=="__main__":
    rows=list(csv.DictReader(open("content.csv")))
    rows=bulk_metadata(rows,"review_cycle","2026-Q1")
    pages=migrate(rows)
    json.dump(pages,open("migrated.json","w"),indent=2)
    print(f"migrated {len(pages)} pages; issues:",[brand_check(p['body']) for p in pages])

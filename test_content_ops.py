from content_ops import sanitise, bulk_metadata, migrate, brand_check
def test_sanitise_removes_script_and_handlers():
    out=sanitise("<p onclick='x()'>Hi</p><script>bad()</script>")
    assert "script" not in out and "onclick" not in out
def test_alt_remediation_flagged():
    assert "missing alt text" in brand_check(sanitise("<img src='a.png'>"))
def test_bulk_metadata():
    rows=bulk_metadata([{"title":"A"},{"title":"B"}],"review_cycle","2026-Q1")
    assert all(r["review_cycle"]=="2026-Q1" and r["status"]=="updated" for r in rows)
def test_migrate_slug_and_tags():
    p=migrate([{"title":"AI in Audit!","owner":"DG","tags":"ai;audit","body":"<h1>x</h1>"}])[0]
    assert p["slug"]=="ai-in-audit" and p["metadata"]["tags"]==["ai","audit"]
def test_jquery_template_present():
    html=open("index.html").read()
    assert "jquery" in html and '$("#q")' in html and "render(pages)" in html

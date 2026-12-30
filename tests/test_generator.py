from pathlib import Path
from pac_tools.generator import load_domains, render_pac, normalize_domain

def test_normalize_domain():
    assert normalize_domain(" Example.COM. ") == "example.com"

def test_load_domains(tmp_path: Path):
    f = tmp_path / "zi.txt"
    f.write_text("example.com|1.2.3.4\n# comment\nbad domain\nok.org|5.6.7.8\n", encoding="utf-8")
    assert load_domains(f) == {"example.com", "ok.org"}

def test_render_pac_contains_domains():
    pac = render_pac({"example.com", "ok.org"})
    assert '"example.com"' in pac
    assert "FindProxyForURL" in pac
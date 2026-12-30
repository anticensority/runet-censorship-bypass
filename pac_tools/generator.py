import re
from pathlib import Path

DOMAIN_RE = re.compile(r"^[a-z0-9.-]+$")

def normalize_domain(d: str) -> str:
    d = d.strip().lower().strip(".")
    if not DOMAIN_RE.match(d):
        raise ValueError(f"bad domain: {d!r}")
    return d

def load_domains(path: Path) -> set[str]:
    domains = set()
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        d = line.split("|")[0].strip()
        if d:
            try:
                domains.add(normalize_domain(d))
            except ValueError:
                pass
    return domains

def render_pac(domains: set[str]) -> str:
    js_list = ",\n".join(f'  "{d}"' for d in sorted(domains))
    return f"""function FindProxyForURL(url, host) {{
  var blocked = new Set([
{js_list}
  ]);
  host = host.toLowerCase();
  for (var d of blocked) {{
    if (host === d || host.endsWith("." + d)) return "PROXY 127.0.0.1:9050";
  }}
  return "DIRECT";
}}
"""
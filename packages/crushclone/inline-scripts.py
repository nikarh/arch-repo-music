"""Puts the scripts a page loads from cdnjs into the page, and takes its web fonts out.

inline-scripts.py <page.html> <directory with name-version.min.js>

Every file has to match the integrity hash the page gives for it. Fails if the page still refers to the network."""

import base64
import hashlib
import re
import sys
from pathlib import Path

page, scripts = Path(sys.argv[1]), Path(sys.argv[2])
html = page.read_text()


def inline(match):
    name, version, integrity = match.groups()
    code = (scripts / f"{name}-{version}.min.js").read_bytes()
    found = "sha384-" + base64.b64encode(hashlib.sha384(code).digest()).decode()
    if found != integrity:
        sys.exit(f"{name} {version}: {found}, the page wants {integrity}")
    return "<script>" + code.decode().replace("</script", "<\\/script") + "</script>"


html = re.sub(r"^\s*@import url\('https://fonts\.googleapis\.com[^\n]*\n", "", html, flags=re.M)
html = re.sub(r" https://(cdnjs\.cloudflare|fonts\.googleapis)\.com", "", html)
html = html.replace(" font-src https://fonts.gstatic.com;", "")
if left := [u for u in re.findall(r"https://[^\"' )]+", html) if "cdnjs.cloudflare.com/ajax/libs/" not in u]:
    sys.exit(f"the page still loads {left}")
html, count = re.subn(
    r'<script src="https://cdnjs\.cloudflare\.com/ajax/libs/([\w-]+)/([\d.]+)/[^"]+"\s+integrity="([^"]+)"[^>]*></script>',
    inline,
    html,
)
if not count or "cdnjs.cloudflare.com/ajax" in html:
    sys.exit("the page loads its scripts in another way now")
page.write_text(html)

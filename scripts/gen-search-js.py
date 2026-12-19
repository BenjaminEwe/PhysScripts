#!/usr/bin/env python3
"""Generate search.js from search.json for file:// protocol support.

MkDocs Material/Zensical's search plugin has a legacy fallback for the
file:// protocol that loads search.js and expects a global __index
variable. Web Workers (used for search.json on http/https) are blocked
on file:// by browser security, so we generate search.js as a shim.
"""

import json
import sys
from pathlib import Path

site_dir = Path(sys.argv[1] if len(sys.argv) > 1 else "site")
search_json = site_dir / "search.json"
search_js = site_dir / "search.js"

if not search_json.exists():
    print(f"Error: {search_json} not found", file=sys.stderr)
    sys.exit(1)

with open(search_json) as f:
    data = json.load(f)

with open(search_js, "w") as f:
    f.write("window.__index = ")
    json.dump(data, f)
    f.write(";\n")

print(f"Generated {search_js}")

#!/usr/bin/env python3
"""Generate a single self-contained HTML file from the built Zensical site.

Extracts article content from each page and combines into one HTML file
with inline CSS, MathJax, and a simple client-side search.
Works offline via file:// with no external resource loads.
"""

import json
import re
import sys
from pathlib import Path

site_dir = Path(sys.argv[1] if len(sys.argv) > 1 else "site")
output_file = Path(sys.argv[2] if len(sys.argv) > 2 else "physcripts-docs.html")

# Find all HTML pages (excluding 404)
pages = sorted(site_dir.glob("*.html"))
pages = [p for p in pages if p.name != "404.html"]

# Extract page contents
page_contents = []
for page in pages:
    html = page.read_text()
    match = re.search(r'<article[^>]*>(.*?)</article>', html, re.DOTALL)
    if match:
        content = match.group(1)
        title_match = re.search(r"<h1[^>]*>(.*?)</h1>", content, re.DOTALL)
        title = re.sub(r"<[^>]+>", "", title_match.group(1)) if title_match else page.stem
        content = re.sub(r"<script[^>]*>.*?</script>", "", content, flags=re.DOTALL)
        page_contents.append({
            "id": page.stem,
            "title": title,
            "content": content,
        })

# Read search index
search_data = json.loads((site_dir / "search.json").read_text())
search_items = search_data.get("items", [])

# Read MathJax for inlining
mathjax_path = site_dir / "javascripts" / "mathjax" / "tex-mml-chtml.js"
mathjax_content = mathjax_path.read_text() if mathjax_path.exists() else ""

# Build navigation links
nav_links = "\n".join(
    '    <a href="#{}">{}</a>'.format(p["id"], p["title"]) for p in page_contents
)

# Build pages HTML
pages_html = "\n".join(
    '  <section class="page" id="{}">\n{}\n  </section>'.format(p["id"], p["content"])
    for p in page_contents
)

# Search index as JSON
search_json = json.dumps(search_items)

CSS = """
    :root {
      --primary: #2196f3;
      --text: #1a1a2e;
      --bg: #ffffff;
      --code-bg: #f5f5f5;
      --border: #e0e0e0;
    }
    @media (prefers-color-scheme: dark) {
      :root {
        --text: #e0e0e0;
        --bg: #1a1a2e;
        --code-bg: #2d2d2d;
        --border: #404040;
      }
    }
    * { box-sizing: border-box; }
    body {
      font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif;
      line-height: 1.6;
      color: var(--text);
      background: var(--bg);
      max-width: 900px;
      margin: 0 auto;
      padding: 1rem;
    }
    header { border-bottom: 2px solid var(--primary); padding-bottom: 1rem; margin-bottom: 1rem; }
    header h1 { margin: 0; color: var(--primary); }
    nav { background: var(--code-bg); padding: 0.75rem; border-radius: 4px; margin-bottom: 1rem; }
    nav a { color: var(--primary); text-decoration: none; margin-right: 0.75rem; font-size: 0.9rem; }
    nav a:hover { text-decoration: underline; }
    .page { display: none; }
    .page.active { display: block; }
    .page h1 { color: var(--primary); border-bottom: 1px solid var(--border); padding-bottom: 0.5rem; }
    .page h2 { margin-top: 1.5rem; }
    code { background: var(--code-bg); padding: 0.1rem 0.3rem; border-radius: 3px; font-family: 'Consolas', 'Monaco', monospace; font-size: 0.9em; }
    pre { background: var(--code-bg); padding: 1rem; border-radius: 4px; overflow-x: auto; border: 1px solid var(--border); }
    pre code { background: none; padding: 0; }
    table { border-collapse: collapse; width: 100%; margin: 1rem 0; }
    th, td { border: 1px solid var(--border); padding: 0.5rem; text-align: left; }
    th { background: var(--code-bg); }
    .admonition { padding: 0.75rem; margin: 1rem 0; border-radius: 4px; border-left: 4px solid var(--primary); background: var(--code-bg); }
    .admonition-title { font-weight: bold; }
    #search-box { width: 100%; padding: 0.5rem; font-size: 1rem; border: 1px solid var(--border); border-radius: 4px; margin-bottom: 1rem; background: var(--bg); color: var(--text); }
    #search-results { display: none; background: var(--code-bg); padding: 0.75rem; border-radius: 4px; margin-bottom: 1rem; }
    #search-results .result { padding: 0.25rem 0; cursor: pointer; color: var(--primary); }
    #search-results .result:hover { text-decoration: underline; }
    footer { margin-top: 2rem; padding-top: 1rem; border-top: 1px solid var(--border); font-size: 0.85rem; opacity: 0.7; }
"""

MATHJAX_CONFIG = """
    window.MathJax = {
      tex: { inlineMath: [['\\\\(', '\\\\)']], displayMath: [['\\\\[', '\\\\]']] },
      options: { ignoreHtmlClass: '.*', processHtmlClass: 'arithmatex' }
    };
"""

APP_JS = """
    const searchIndex = SEARCH_INDEX_PLACEHOLDER;

    function showPage(id) {
      document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
      const page = document.getElementById(id);
      if (page) page.classList.add('active');
      document.getElementById('search-results').style.display = 'none';
      document.getElementById('search-box').value = '';
      window.scrollTo(0, 0);
    }

    function searchDocs() {
      const query = document.getElementById('search-box').value.toLowerCase();
      const resultsDiv = document.getElementById('search-results');
      if (query.length < 2) {
        resultsDiv.style.display = 'none';
        return;
      }
      const results = searchIndex.filter(item =>
        item.title.toLowerCase().includes(query) ||
        item.text.toLowerCase().includes(query)
      ).slice(0, 10);
      if (results.length === 0) {
        resultsDiv.innerHTML = '<em>No results found</em>';
      } else {
        resultsDiv.innerHTML = results.map(r => {
          const pageId = r.location.split('.')[0].split('#')[0];
          return '<div class="result" onclick="showPage(\\'' + pageId + '\\')">' + r.title + '</div>';
        }).join('');
      }
      resultsDiv.style.display = 'block';
    }

    document.querySelectorAll('nav a').forEach(a => {
      a.addEventListener('click', e => {
        e.preventDefault();
        showPage(a.getAttribute('href').slice(1));
      });
    });

    function route() {
      const hash = location.hash.slice(1) || 'index';
      showPage(hash);
    }
    window.addEventListener('hashchange', route);
    route();
"""

app_js = APP_JS.replace("SEARCH_INDEX_PLACEHOLDER", search_json)

html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>PhysScripts Documentation</title>
  <style>""" + CSS + """  </style>
  <script>""" + MATHJAX_CONFIG + """  </script>
  <script>
""" + mathjax_content + """
  </script>
</head>
<body>
  <header>
    <h1>PhysScripts Documentation</h1>
    <p>Python scripts for physics problems, based on OpenStax University Physics</p>
  </header>

  <input type="text" id="search-box" placeholder="Search documentation..." onkeyup="searchDocs()">
  <div id="search-results"></div>

  <nav>
""" + nav_links + """
  </nav>

""" + pages_html + """

  <footer>
    <p>Generated from PhysScripts documentation. Works offline.</p>
  </footer>

  <script>""" + app_js + """  </script>
</body>
</html>
"""

output_file.write_text(html)
print("Generated {} ({:,} bytes, {} pages)".format(output_file, len(html), len(page_contents)))

PhysScripts Documentation
=========================

This package contains the PhysScripts documentation in a format that
works offline.

Quick Start (Windows)
---------------------
1. Double-click START-HERE.bat
2. Your browser will open http://localhost:8000
3. Press Ctrl+C in the terminal window to stop the server

Requirements
------------
- Python 3 (for the local web server)
- A web browser

Manual Server Start
-------------------
If the .bat file does not work, open a terminal in the "docs" folder
and run:

    python -m http.server 8000

Then open http://localhost:8000 in your browser.

Contents
--------
  START-HERE.bat    Windows launcher script
  README.txt        This file
  docs/             Documentation site files
    index.html      Main entry point
    search.json     Search index (used by the local server)
    search.js       Search index (file:// fallback)
    assets/         CSS, JavaScript, fonts, images
    ...             Chapter pages

Notes
-----
- The documentation works fully offline. No internet connection needed.
- Math formulas are rendered using a locally bundled MathJax.
- Fonts (Inter, JetBrains Mono) are bundled locally.
- Search works when using the local web server.

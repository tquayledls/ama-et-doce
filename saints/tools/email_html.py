#!/usr/bin/env python3
"""Turn a Saint of the Day entry into the HTML that is emailed.

Usage: python3 saints/tools/email_html.py saints/entries/<date>-<slug>.html > email.html

The entry is the source for both the web page and the email. On the web, margin notes
([[anchor words::note]]) show beside or under the text; Outlook cannot do that, so here each
marker is reduced to its anchor words. Everything else passes through unchanged.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_page import NOTE

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stdout.write(NOTE.sub(r"\1", open(sys.argv[1], encoding="utf-8").read()))

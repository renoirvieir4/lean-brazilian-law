#!/usr/bin/env python3
"""Search the Civil Code, its rules, its faults and the reform bill from the command line.

  python3 tools/search.py usucapiao                 # words of the Code (accents and case ignored)
  python3 tools/search.py "separação judicial" -n 50
  python3 tools/search.py companheiro --in heading:"LIVRO V"
  python3 tools/search.py --art 1.829               # everything about one article (its index page)
  python3 tools/search.py prohibition --field rules # typed rules
  python3 tools/search.py wrongReference --field faults
  python3 tools/search.py "convivente" --field bill  # the wording PL nº 4/2025 proposes

The query is SQLite FTS5 syntax over index/codigo-civil.sqlite (tools/index.py builds it): words, "exact phrases",
prefix*, AND / OR / NOT.
"""
import argparse
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "index/codigo-civil.sqlite"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("query", nargs="?")
    ap.add_argument("--field", choices=["words", "rules", "faults", "bill", "heading"], default=None,
                    help="search one field only (default: all)")
    ap.add_argument("--in", dest="within", default=None, help='restrict to a heading, e.g. heading:"LIVRO V"')
    ap.add_argument("--art", help="print an article's index page")
    ap.add_argument("-n", type=int, default=20, help="how many results (default 20)")
    a = ap.parse_args()
    if a.art:
        page = ROOT / "index/artigos" / (a.art.replace(".", "") + ".md")
        print(page.read_text(encoding="utf-8") if page.exists() else f"no page for art. {a.art}")
        return
    if not a.query:
        ap.print_help()
        return
    q = a.query if not a.field else f'{a.field}:({a.query})'
    if a.within:
        q = f"({q}) AND {a.within}"
    con = sqlite3.connect(DB)
    rows = con.execute("SELECT id, art, unit, snippet(units_fts, -1, '[', ']', '…', 16) FROM units_fts WHERE units_fts MATCH ? "
                       "ORDER BY rank LIMIT ?", (q, a.n)).fetchall()
    total = con.execute("SELECT count(*) FROM units_fts WHERE units_fts MATCH ?", (q,)).fetchone()[0]
    for _id, art, unit, snip in rows:
        print(f"art. {art}, {unit}: {snip}")
    print(f"-- {len(rows)} of {total} units", file=sys.stderr)


if __name__ == "__main__":
    main()

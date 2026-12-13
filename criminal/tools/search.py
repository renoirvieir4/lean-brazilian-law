#!/usr/bin/env python3
"""Search the Criminal Code and the white-collar crime laws, their rules, faults and penalties from the command line.

  python3 tools/search.py lavagem                    # words of the corpus (accents and case ignored)
  python3 tools/search.py "instituição financeira" -n 50
  python3 tools/search.py ocultar --ins L9613        # one instrument (CP, L7492, L9613, L8137, L6385, ...)
  python3 tools/search.py corrupcao --in heading:"ADMINISTRAÇÃO PÚBLICA"
  python3 tools/search.py --art CP:317               # everything about one article (its index page)
  python3 tools/search.py crime --field rules        # typed rules
  python3 tools/search.py staleName --field faults
  python3 tools/search.py "reclusão de 3 anos" --field penalty

The query is SQLite FTS5 syntax over index/penal.sqlite (tools/index.py builds it): words, "exact phrases",
prefix*, AND / OR / NOT.
"""
import argparse
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "index/penal.sqlite"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("query", nargs="?")
    ap.add_argument("--field", choices=["words", "rules", "faults", "penalty", "heading"], default=None,
                    help="search one field only (default: all)")
    ap.add_argument("--in", dest="within", default=None, help='restrict to a heading, e.g. heading:"LIVRO V"')
    ap.add_argument("--art", help="print an article's index page (CP:121, L9613:1)")
    ap.add_argument("--ins", help="restrict to one instrument (CP, L7492, L9613, L8137, L6385, L12850, L8176, L1521, L4729, L12846)")
    ap.add_argument("-n", type=int, default=20, help="how many results (default 20)")
    a = ap.parse_args()
    if a.art:
        ins, _, n = a.art.partition(":")
        page = ROOT / "index/artigos" / ins / (n + ".md")
        print(page.read_text(encoding="utf-8") if page.exists() else f"no page for {a.art} (write it as CP:121, L9613:1)")
        return
    if not a.query:
        ap.print_help()
        return
    q = a.query if not a.field else f'{a.field}:({a.query})'
    if a.within:
        q = f"({q}) AND {a.within}"
    con = sqlite3.connect(DB)
    extra, args = (" AND ins = ?", (a.ins,)) if a.ins else ("", ())
    rows = con.execute("SELECT id, art, unit, snippet(units_fts, -1, '[', ']', '…', 16) FROM units_fts WHERE units_fts MATCH ?" + extra +
                       " ORDER BY rank LIMIT ?", (q, *args, a.n)).fetchall()
    total = con.execute("SELECT count(*) FROM units_fts WHERE units_fts MATCH ?" + extra, (q, *args)).fetchone()[0]
    for _id, art, unit, snip in rows:
        print(f"{art}, {unit or 'caput'}: {snip}")
    print(f"-- {len(rows)} of {total} units", file=sys.stderr)


if __name__ == "__main__":
    main()

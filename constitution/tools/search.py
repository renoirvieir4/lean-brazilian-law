#!/usr/bin/env python3
"""Search the Constitution, the ADCT and the amendments' own articles, their rules and faults, from the command line.

  python3 tools/search.py precatório                  # words of the corpus (accents and case ignored)
  python3 tools/search.py "imposto sobre bens e serviços" -n 50
  python3 tools/search.py aposentadoria --ins EC103   # one instrument (CF, ADCT, EC1 ... EC142, ECR1 ... ECR6)
  python3 tools/search.py juízes --in heading:"PODER JUDICIÁRIO"
  python3 tools/search.py --art CF:5                  # everything about one article (its index page)
  python3 tools/search.py allocation --field rules    # typed rules
  python3 tools/search.py heldUnconstitutional --field faults

The query is SQLite FTS5 syntax over index/constituicao.sqlite (tools/index.py builds it): words, "exact phrases",
prefix*, AND / OR / NOT.
"""
import argparse
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "index/constituicao.sqlite"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("query", nargs="?")
    ap.add_argument("--field", choices=["words", "rules", "faults", "heading"], default=None,
                    help="search one field only (default: all)")
    ap.add_argument("--in", dest="within", default=None, help='restrict to a heading, e.g. heading:"LIVRO V"')
    ap.add_argument("--art", help="print an article's index page (CF:5, ADCT:107-A, EC103:20)")
    ap.add_argument("--ins", help="restrict to one instrument (CF, ADCT, EC1 ... EC142, ECR1 ... ECR6)")
    ap.add_argument("-n", type=int, default=20, help="how many results (default 20)")
    a = ap.parse_args()
    if a.art:
        ins, _, n = a.art.partition(":")
        page = ROOT / "index/artigos" / ins / (n + ".md")
        print(page.read_text(encoding="utf-8") if page.exists() else f"no page for {a.art} (write it as CF:5, ADCT:107-A, EC103:20)")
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

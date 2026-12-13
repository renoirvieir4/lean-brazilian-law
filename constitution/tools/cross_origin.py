#!/usr/bin/env python3
"""Where a cross-check fault's code words come from: the law as enacted or amended, or the compilation only. Each code's
own check (its tools/verify_faults.py, against the texts as published in its data/source2/) is run from the pinned
package, so the answer is the one that code's project gives for its own faults.

    from cross_origin import origin   # origin("cc" | "penal", label, path, words, kind) -> (origin, reason)
"""
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PKG = ROOT / "audit/.lake/packages"
_mods, _penal_units = {}, None


def _load(name, pkg):
    if name not in _mods:
        tools = PKG / pkg / "tools"
        sys.path.insert(0, str(tools))
        spec = importlib.util.spec_from_file_location(name, tools / "verify_faults.py")
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        sys.path.remove(str(tools))
        _mods[name] = m
    return _mods[name]


def origin(code, label, path, words, kind):
    global _penal_units
    if code == "cc":
        vf = _load("cc_verify", "lean-brazilian-civil-code")
        lab = label[3:] if label.startswith("CC:") else label
        return vf.origin_of({"site": [lab, path], "words": words, "kind": kind, "introducedBy": "",
                             "evidence": {"type": "reading"}})
    vf = _load("penal_verify", "lean-brazilian-criminal-code")
    if _penal_units is None:
        _penal_units = {}
        c = json.loads((PKG / "lean-brazilian-criminal-code/data/corpus.json").read_text(encoding="utf-8"))
        for i in c["instruments"]:
            for a in i["articles"]:
                for u in a["units"]:
                    _penal_units[(i["id"] + ":" + a["label"], u["path"])] = (i["id"], u)
    ins, u = _penal_units.get((label, path), (label.split(":")[0], None))
    return vf.origin_of({"site": [label, path], "words": words, "kind": kind, "evidence": {"type": "reading"}}, u, ins,
                        (u["words"] + " " + u.get("printed", "")) if u else "")


if __name__ == "__main__":
    print(origin("cc", "CC:1.580", "p2", "no caso de comprovada separação de fato por mais de dois anos", "contradiction"))
    print(origin("penal", "CP:97", "p1", "será por tempo indeterminado", "contradiction"))
    print(origin("penal", "L9613:17-D", "", "Em caso de indiciamento de servidor público", "contradiction"))

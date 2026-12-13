#!/usr/bin/env python3
"""A list item that ends with a full stop although another item of the same list follows it: the mark of an inciso or
alínea that closed its list until an amendment added items after it, leaving its full stop. Mirrors `listStopFaults`
(BrConst/Kernel/Numbering.lean), which the kernel proves over the corpus (BrConst/Checks.lean)."""
import re


def kind(seg):
    if re.fullmatch(r"[IVXLC]+(?:-[A-Z])?", seg):
        return "inciso"
    if re.fullmatch(r"[a-z](?:-[A-Z])?", seg):
        return "alinea"
    if re.fullmatch(r"\d+", seg):
        return "item"
    return None


def list_stops(arts):
    out = []
    for a in arts:
        U = a["units"]
        for i, u in enumerate(U):
            if u["status"] != "inForce" or not u["path"]:
                continue
            segs = u["path"].split("/")
            k = kind(segs[-1])
            if k is None:
                continue
            parent = "/".join(segs[:-1])
            nxt = None
            for v in U[i + 1:]:
                vs = v["path"].split("/")
                if len(vs) == len(segs) and "/".join(vs[:-1]) == parent and kind(vs[-1]) == k:
                    nxt = v
                    break
                if len(vs) <= len(segs) and "/".join(vs[:len(segs) - 1]) != parent:
                    break
            if nxt is not None and nxt["status"] == "inForce" and u["words"].rstrip().endswith("."):
                out.append((a["label"], u["path"], nxt["path"]))
    return out

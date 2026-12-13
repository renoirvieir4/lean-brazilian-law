#!/usr/bin/env python3
"""Python mirror of the kernel's figure reader (BrConst/Kernel/Words.lean, `figureAgrees`), used to write the lists the
kernel then proves. Not trusted: every list it writes is re-proved by `decide`."""
import re

UNITS = {"zero": 0, "um": 1, "uma": 1, "dois": 2, "duas": 2, "três": 3, "quatro": 4, "cinco": 5, "seis": 6, "sete": 7,
         "oito": 8, "nove": 9, "dez": 10, "onze": 11, "doze": 12, "treze": 13, "quatorze": 14, "catorze": 14, "quinze": 15,
         "dezesseis": 16, "dezessete": 17, "dezoito": 18, "dezenove": 19, "vinte": 20, "trinta": 30, "quarenta": 40,
         "cinquenta": 50, "cinqüenta": 50, "sessenta": 60, "setenta": 70, "oitenta": 80, "noventa": 90, "cem": 100,
         "cento": 100, "duzentos": 200, "duzentas": 200, "trezentos": 300, "trezentas": 300, "quatrocentos": 400,
         "quatrocentas": 400, "quinhentos": 500, "quinhentas": 500, "seiscentos": 600, "seiscentas": 600,
         "setecentos": 700, "setecentas": 700, "oitocentos": 800, "oitocentas": 800, "novecentos": 900, "novecentas": 900}
BIG = {"mil": 1000, "milhão": 10**6, "milhões": 10**6, "bilhão": 10**9, "bilhões": 10**9}
DEN = {"meio": 2, "meia": 2, "terço": 3, "terços": 3, "quarto": 4, "quartos": 4, "quinto": 5, "quintos": 5, "sexto": 6,
       "sextos": 6, "sétimo": 7, "sétimos": 7, "oitavo": 8, "oitavos": 8, "nono": 9, "nonos": 9, "décimo": 10, "décimos": 10}
NUMWORDS = set(UNITS) | set(BIG) | set(DEN) | {"e", "por", "cento", "inteiro", "inteiros", "décimo", "décimos", "centésimo",
                                               "centésimos", "milésimo", "milésimos", "avos", "reais", "real", "de",
                                               "centavo", "centavos"}


def words_value(ws):
    """ptWordsAux: cardinals with "e", "mil", "milhão", "bilhão"; a comma between groups ("um mil, quinhentos")."""
    acc = cur = 0
    for w in ws:
        w = w.rstrip(",")
        if w == "e":
            continue
        if w in BIG:
            m = BIG[w]
            if m == 1000:
                acc += (cur or 1) * 1000
            else:
                acc = (acc + (cur or 1)) * m if False else acc + (cur or 1) * m
            cur = 0
            continue
        if w not in UNITS:
            return None
        cur += UNITS[w]
    return acc + cur


def strip_unit(ws):
    if ws[-2:] == ["por", "cento"]:
        return ws[:-2]
    if ws and ws[-1] in ("reais", "real"):
        ws = ws[:-1]
        if ws and ws[-1] == "de":
            ws = ws[:-1]
    return ws


def dec_words(ws):
    """"vinte e um inteiros e cinco décimos" -> value in thousandths (21500); "setenta e cinco centésimos" -> 750."""
    if not ws:
        return None
    if ws[-2:] in (["e", "meio"], ["e", "meia"]):
        a = words_value(ws[:-2])
        return None if a is None else a * 1000 + 500
    scale = {"décimo": 100, "décimos": 100, "centésimo": 10, "centésimos": 10, "milésimo": 1, "milésimos": 1}
    if ws[-1] in scale:
        sc = scale[ws[-1]]
        body = ws[:-1]
        if "inteiro" in body or "inteiros" in body:
            k = body.index("inteiro") if "inteiro" in body else body.index("inteiros")
            ip, fp = body[:k], body[k + 1:]
            if fp and fp[0] == "e":
                fp = fp[1:]
        else:
            ip, fp = [], body
        a = words_value(ip) if ip else 0
        b = words_value(fp)
        if a is None or b is None:
            return None
        return a * 1000 + b * sc
    if ws[-1] in ("inteiro", "inteiros"):
        a = words_value(ws[:-1])
        return None if a is None else a * 1000
    a = words_value(ws)
    return None if a is None else a * 1000


def dec_digits(s):
    s = s.replace(".", "")
    if "," in s:
        i, f = s.split(",")
        if not i.isdigit() or not f.isdigit() or len(f) > 3:
            return None
        return int(i) * 1000 + int((f + "000")[:3])
    return int(s) * 1000 if s.isdigit() else None


def money_words(raw):
    if "reais" in raw:
        k = raw.index("reais")
    elif "real" in raw:
        k = raw.index("real")
    else:
        return None
    r = words_value(raw[:k])
    rest = raw[k + 1:]
    if r is None:
        return None
    if not rest:
        return r * 100
    if rest[0] != "e" or rest[-1] not in ("centavo", "centavos"):
        return None
    c = words_value(rest[1:-1])
    return None if c is None else r * 100 + c


def money_digits(ds):
    ds = ds.replace(".", "")
    if "," not in ds:
        return None
    i, f = ds.split(",")
    return int(i) * 100 + int(f) if i.isdigit() and f.isdigit() and len(f) == 2 else None


def agrees(digits, words):
    raw = [w for w in words.replace(",", " ").split()]
    if "centavo" in raw or "centavos" in raw:
        md = money_digits(digits.replace("R$", "").replace(" ", ""))
        return md is not None and md == money_words(raw)
    ws = strip_unit([w for w in words.replace(",", " , ").split() if w != ","])
    ds = digits.replace("R$", "").strip()
    if ds.endswith("%"):
        ds = ds[:-1]
    if ds.endswith(",00"):
        ds = ds[:-3]
    if "/" in ds:
        n, d = ds.split("/")
        if not n.isdigit() or not d.isdigit():
            return False
        if ws and ws[-1] == "avos":
            body = ws[:-1]
            return any(words_value(body[:k]) == int(n) and words_value(body[k:]) == int(d) for k in range(1, len(body)))
        if ws and ws[-1] in DEN:
            return words_value(ws[:-1]) == int(n) and DEN[ws[-1]] == int(d)
        return False
    v = dec_digits(ds)
    return v is not None and dec_words(ws) == v

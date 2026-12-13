"""Review and draft issue by issue. Free prose and evidence are never certified."""
import datetime
import html
import json
import re
import unicodedata

from corpus import TEXTS, key

# Each named case must cite at least one relevant article. Sufficiency and
# applicability of that article to the facts still need legal analysis.
CASES = {
    "constitution": {"vote": {"CF:69", "CF:60", "CF:86"}, "amendment": {"CF:60"},
                     "candidate": {"CF:12", "CF:14"}, "military": {"CF:14"},
                     "municipality": {"CF:29", "CF:29-A"}},
    "civil": {"penalty": {"CC:412", "CC:413"}, "notice": {"CC:599"},
              "prescription": {"CC:205", "CC:206"},
              "possession": {"CC:102", "CC:1.238", "CC:1.239", "CC:1.240", "CC:1.242", "CC:1.244"}},
    "criminal": {"legality": {"CP:1", "CP:2", "CP:27"}, "agreement": {"CPP:28-A"},
                 "substitution": {"CP:44"}, "balance": {"CP:44"},
                 "prescription": {"CP:109", "CP:114", "CP:115"}},
}
FACT_STATUS = {"documented": "documentado", "assumed": "hipótese",
               "disputed": "controvertido", "unknown": "desconhecido"}


def shape(obj, fields):
    if not isinstance(obj, dict) or set(obj) != set(fields.split()):
        raise ValueError(f"Expected exactly the following fields: {fields}")


def many(items, *, required=False):
    if not isinstance(items, list) or (required and not items):
        raise ValueError("Expected " + ("a nonempty" if required else "a") + " list.")
    return items


def string(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Expected a nonempty text field.")
    return value


def prose(obj, fields):
    for k in fields.split():
        string(obj[k])


def canonical(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def normalized(text):
    return " ".join(unicodedata.normalize("NFC", text).split())


def unresolved(result):
    if isinstance(result, dict):
        return (bool(result.keys() & {"review", "missing"})
                or any(unresolved(value) for value in result.values()))
    return isinstance(result, list) and any(map(unresolved, result))


def verify_unit(citation, corpus, apps, problems):
    shape(citation, "ref quote applications")
    prose(citation, "ref quote")
    ref = citation["ref"]
    applications = many(citation["applications"])
    if ref not in corpus.units:
        problems.append(f"{ref} ausente da base local")
        return {"ref": ref, "status": "absent", "quote_matches": False}
    unit = corpus.units[ref]
    valid = normalized(citation["quote"]) == normalized(unit["words"])
    if not valid:
        problems.append(f"{ref} diverge da íntegra do dispositivo")
    if unit["status"] != "inForce":
        problems.append(f"{ref} consta como {unit['status']}")
    if unit["source"]["excerpt"]:
        problems.append(f"{ref} pertence a uma fonte parcial. Conferir a íntegra")
    findings = corpus.warnings(ref)
    for hit in findings:
        problems.append(f"{ref} exige revisão de {hit['id']} ({hit['basis']}, {hit['kind']})")
    indices = set()
    for app in applications:
        shape(app, "index trigger exception basis")
        string(app["basis"])
        if type(app["index"]) is not int or app["index"] < 0 or app["index"] in indices:
            raise ValueError("Expected a distinct nonnegative catalog index at this location.")
        indices.add(app["index"])
        for field in ["trigger", "exception"]:
            if app[field] not in (None, "affirmed", "denied", "pending"):
                raise ValueError("Unknown judgment.")
            if app[field] in (None, "pending"):
                problems.append(f"{ref} tem premissa em aberto ({field})")
        if valid and unit["status"] == "inForce":
            apps[unit["domain"]].append(dict(label=unit["label"], path=unit["path"],
                index=app["index"], trigger=app["trigger"], exception=app["exception"]))
    return dict(unit, quote_matches=valid, findings=findings)


def run_cases(tests, sources, lean, problems):
    results = []
    cited = {s["ref"] for s in sources if s["quote_matches"] and s["status"] == "inForce"}
    for test in many(tests):
        shape(test, "domain query expected basis refs")
        prose(test, "domain basis")
        domain, query = test["domain"], test["query"]
        if domain not in CASES or not isinstance(query, dict) or len(query) != 1 or next(iter(query)) not in CASES[domain]:
            raise ValueError("Use a named case model from samples, one query per test.")
        refs = {string(ref) for ref in many(test["refs"], required=True)}
        anchors = CASES[domain][next(iter(query))]
        if not refs <= cited or not anchors.intersection(r.partition("#")[0] for r in refs):
            problems.append(f"Teste de {domain} sem citações válidas no domínio")
            results.append({"skipped": True})
            continue
        if domain == "criminal" and "prescription" in query:
            citation = query["prescription"].get("citation") if isinstance(query["prescription"], dict) else None
            if not isinstance(citation, dict) or key(string(citation.get("label")), string(citation.get("path"))) not in refs:
                raise ValueError("The penalty provision used for prescription must be cited.")
        actual = lean(domain, query)
        match = canonical(actual) == canonical(test["expected"])
        if not match:
            problems.append(f"Resultado de {domain}/{next(iter(query))} diverge do esperado")
        if unresolved(actual):
            problems.append(f"Teste de {domain} contém premissa ausente ou juízo pendente")
        results.append(dict(actual=actual, matches_expected=match))
    return results


def assess(data, corpus, lean):
    shape(data, "title as_of jurisdiction facts issues")
    prose(data, "title as_of jurisdiction")
    if datetime.date.fromisoformat(data["as_of"]).isoformat() != data["as_of"]:
        raise ValueError("Use an ISO date YYYY-MM-DD.")
    facts = {}
    for fact in many(data["facts"], required=True):
        shape(fact, "id text source status")
        prose(fact, "id text source status")
        if fact["status"] not in FACT_STATUS or fact["id"] in facts:
            raise ValueError("Invalid fact status or duplicate fact ID.")
        facts[fact["id"]] = fact
    issues, open_items, used = [], [], set()
    for number, issue in enumerate(many(data["issues"], required=True), 1):
        shape(issue, "question scope fact_ids citations tests argument counterargument request")
        prose(issue, "question scope argument counterargument request")
        problems = []
        links = [string(v) for v in many(issue["fact_ids"], required=True)]
        for fid in links:
            if fid not in facts:
                raise ValueError("Unknown fact ID.")
            used.add(fid)
            if facts[fid]["status"] != "documented":
                problems.append(f"Fato {fid} depende de confirmação ({FACT_STATUS[facts[fid]['status']]})")
        apps = {domain: [] for domain in TEXTS}
        sources = [verify_unit(c, corpus, apps, problems) for c in many(issue["citations"], required=True)]
        if len({s["ref"] for s in sources}) != len(sources):
            raise ValueError("Combine applications for the same unit in one citation.")
        domains = {s.get("domain") for s in sources}
        if "constitution" not in domains:
            problems.append("Falta examinar a base constitucional")
        checks = run_cases(issue["tests"], sources, lean, problems)
        used_refs = {ref for t, check in zip(issue["tests"], checks) if not check.get("skipped")
                     for ref in t["refs"]}
        for c in issue["citations"]:
            if not c["applications"] and c["ref"] not in used_refs:
                problems.append(f"{c['ref']} sem aplicação ou teste associado")
        comparison = None
        if domains & {"civil", "criminal"}:
            for d in sorted(domains & {"civil", "criminal"}):
                if not apps[d]:
                    problems.append(f"Sem regra executável selecionada para {d} na comparação")
            comparison = lean("compare", apps)
            status = comparison["resolution"]["status"]
            if status != "compatible":
                problems.append(f"Comparação constitucional em aberto ({status})")
        elif apps["constitution"]:
            comparison = lean("constitution", {"audit": apps["constitution"]})
            if (comparison["consistent"] != {"ok": {"value": True}}
                    or not any("ok" in row for row in comparison["decisions"])):
                problems.append("Auditoria constitucional sem resultado ativo e coerente")
        elif not checks:
            problems.append("Nenhuma verificação executável selecionada")
        issues.append(dict(sources=sources, tests=checks, applications=apps, lean=comparison, open_items=problems))
        open_items.extend(f"Questão {number} — {item}" for item in problems)
    for fid in sorted(facts.keys() - used):
        open_items.append(f"Fato {fid} não associado a nenhuma questão")
    return dict(snapshot=corpus.snapshot, as_of=data["as_of"], law_currentness_verified=False,
                human_review_required=True, prose_verified=False, facts_verified=False,
                issues=issues, open_items=open_items)


def clean(text):
    """Keep supplied material as one line of plain Markdown text."""
    text = html.escape(" ".join(text.split()), quote=False)
    return re.sub(r"([\\*_\[\]{}|~" + chr(96) + r"])", r"\\\1", text)


def describe(result):
    if isinstance(result, dict) and len(result) == 1:
        tag, details = next(iter(result.items()))
        labels = {"blocked": "bloqueado", "review": "exige revisão", "missing": "dado ausente"}
        if tag in labels and isinstance(details, dict):
            reason = details.get("reason")
            if reason == "publicProperty":
                reason = "natureza pública do bem"
            elif reason == "offenseAge":
                reason = "idade na data do fato"
            return labels[tag] + " (" + clean(str(reason)) + ")"
        if tag == "ok" and isinstance(details, dict):
            return "resultado do modelo — " + clean(canonical(details.get("value")))
    return clean(canonical(result))


def render(data, report):
    heading = "Pendências identificadas" if report["open_items"] else "Verificações executadas sem divergência"
    lines = ["# " + clean(data["title"]), "", "**MINUTA PARA REVISÃO JURÍDICA**", "",
             f"{clean(data['jurisdiction'])} · Data de referência solicitada {data['as_of']}", "",
             f"**{heading}.** O modelo não verifica a vigência na data solicitada, a prova dos fatos "
             "nem a correção jurídica da argumentação.", "", "## Fatos e prova indicada", ""]
    for fact in data["facts"]:
        lines.append(f"- **{clean(fact['id'])}** ({FACT_STATUS[fact['status']]}) "
                     f"{clean(fact['text'])} — {clean(fact['source'])}")
    for n, (issue, result) in enumerate(zip(data["issues"], report["issues"]), 1):
        lines += ["", f"## {n}. {clean(issue['question'])}", "", clean(issue["scope"]),
                  "", "Fatos considerados — " + ", ".join(map(clean, issue["fact_ids"])),
                  "", "### Fundamentos indicados", ""]
        for citation, s in zip(issue["citations"], result["sources"]):
            ref = clean(s["ref"])
            if not s["quote_matches"] or s["status"] != "inForce":
                lines.append(f"- {ref} — citação excluída. Conferir o texto e a vigência.")
                continue
            lines += [f"- [{ref}]({s['source']['url']}) — “{clean(s['words'])}”"]
            for note in s["notes"]:
                lines.append("  - " + clean(note))
            for hit in s["findings"]:
                lines.append(f"  - Conferir {clean(hit['id'])} · {clean(hit['kind'])}")
            for app in citation["applications"]:
                lines.append(f"  - Regra {app['index']} · incidência {app['trigger'] or 'desconhecida'}"
                             f" · exceção {app['exception'] or 'desconhecida'} — {clean(app['basis'])}")
        lines += ["", "### Tese proposta", "", clean(issue["argument"]), "",
                  "### Objeção e limites", "", clean(issue["counterargument"]), "",
                  "### Encaminhamento proposto", "", clean(issue["request"]), "",
                  "### Conferência do modelo", ""]
        outcome = result["lean"]
        if outcome and "resolution" in outcome:
            res = outcome["resolution"]
            names = {"prohibition": "proibição", "permission": "permissão", "duty": "dever"}
            lines.append(f"- Comparação constitucional — {res['status']}. "
                         "Modalidades que prevalecem no modelo — " +
                         (", ".join(dict.fromkeys(names[f] for f in res["controlling"])) or "nenhuma"))
        elif outcome:
            lines.append("- Auditoria constitucional — " + clean(canonical(outcome)))
        for test, check in zip(issue["tests"], result["tests"]):
            lines.append(f"- {test['domain']}/{next(iter(test['query']))} — {clean(test['basis'])}")
            lines.append("  - Resultado — " + describe(check["actual"]) if "actual" in check else "  - Sem execução")
            lines.append("  - Esperado — " + describe(test["expected"]))
        if not outcome and not result["tests"]:
            lines.append("Sem teste aplicável.")
    lines += ["", "## Revisão antes de qualquer uso", ""]
    lines.extend("- " + clean(item) for item in report["open_items"])
    lines += ["- Confirmar documentos, datas, competência, procedimento, prazos e legislação especial.",
              "- Conferir a redação aplicável e os precedentes nas fontes oficiais. Rever as premissas, "
              "as exceções e cada pedido com profissional habilitado.", "",
              "Identificador SHA-256 do manifesto da base — " + report["snapshot"]]
    return "\n".join(lines)

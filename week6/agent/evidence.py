#!/usr/bin/env python3
"""Load an evidence packet (formats: app/contracts/evidence.md). Import it; it draws no conclusions.

from evidence import load
ev = load("incident")
ev["api"|"router"|"worker"|"egress"|"export"]  lists of dicts, in file order, corrupted rows removed
ev["skipped"]   {file: corrupted rows, counted each time they appear}
ev["snapshots"] {name: parsed state}
Every record has _line. Repeated (re-shipped) rows are KEPT: de-duplicate on ids yourself.
Times are as written by each host (unsynchronised); file order is not event order.
api, worker: JSON fields as logged.  router: ts plus key=value fields (all strings).
egress: ts, url, status ("000" when none), err, webhook-id, attempt, event, bytes.
export: header fields, plus amount_dec (Decimal, major units) and delivery_ids, the known
        full delivery ids that start with webhook_id (exactly one means it is resolved).
"""
import csv, glob, gzip, json, os, re
from decimal import Decimal

TOKEN = re.compile(r'([\w.-]+)=("(?:[^"\\]|\\.)*"|\S*)')


def _json(path, opener):
    good, bad = [], 0
    with opener(path, "rt", encoding="utf-8", errors="replace") as f:
        for n, line in enumerate(f, 1):
            if not line.strip():
                continue
            try:
                r = json.loads(line)
                assert isinstance(r, dict)
            except (ValueError, AssertionError):
                bad += 1
                continue
            r["_line"] = n
            good.append(r)
    return good, bad


def _pairs(path, egress):
    good, bad = [], 0
    with open(path, encoding="utf-8", errors="replace") as f:
        for n, line in enumerate(f, 1):
            line = line.rstrip("\n")
            if not line.strip():
                continue
            found = list(TOKEN.finditer(line))
            last = found[-1] if found else None
            if not last or last.end() != len(line.rstrip()) or last[2] == "" or (last[2][0] == '"' and (len(last[2]) < 2 or last[2][-1] != '"')):
                bad += 1
                continue
            r = {m[1]: m[2].strip('"') for m in found}
            head = line.split()
            r["ts"] = head[0]
            if egress:
                r["url"], r["status"] = head[3], head[4]
            r["_line"] = n
            good.append(r)
    return good, bad


def load(root="incident"):
    p = lambda name: os.path.join(root, name)
    ev, skipped = {}, {}
    for key, name, read in (
        ("api", "api.ndjson", lambda f: _json(f, open)),
        ("router", "router.log", lambda f: _pairs(f, False)),
        ("worker", "worker.jsonl.gz", lambda f: _json(f, gzip.open)),
        ("egress", "egress.log", lambda f: _pairs(f, True)),
    ):
        ev[key], skipped[name] = read(p(name)) if os.path.exists(p(name)) else ([], 0)
    ids = {r[k] for key in ("router", "worker", "egress") for r in ev[key] for k in ("delivery", "webhook-id") if r.get(k)}
    ev["export"], skipped["merchant_export.csv"] = [], 0
    if os.path.exists(p("merchant_export.csv")):
        with open(p("merchant_export.csv"), newline="", encoding="utf-8") as f:
            rows = csv.reader(f)
            header = next(rows)
            for n, row in enumerate(rows, 2):
                if not row:
                    continue
                if len(row) < len(header):
                    skipped["merchant_export.csv"] += 1
                    continue
                r = dict(zip(header, row), _line=n)
                r["amount_dec"] = Decimal(r["amount"].replace(",", ""))
                r["delivery_ids"] = sorted(i for i in ids if i.startswith(r["webhook_id"]))
                ev["export"].append(r)
    ev["skipped"] = skipped
    ev["snapshots"] = {os.path.basename(f): json.load(open(f)) for f in sorted(glob.glob(p("snapshots/*.json")))}
    return ev


if __name__ == "__main__":
    ev = load()
    print("skipped", ev["skipped"], "total", sum(ev["skipped"].values()))
    for key in ("api", "router", "worker", "egress", "export"):
        kind = {"api": "msg", "router": "msg", "worker": "op"}.get(key)
        seen = {}
        for r in ev[key]:
            seen.setdefault(r.get(kind) if kind else key, [0, r])[0] += 1
        print("\n##", key, len(ev[key]), "rows")
        for name, (n, example) in seen.items():
            print(n, {k: str(v) if not isinstance(v, (int, list, type(None))) else v for k, v in example.items()})
    print("\n## snapshots", list(ev["snapshots"]))

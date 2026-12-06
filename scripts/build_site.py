"""data/와 reports/를 모아 docs/data.json을 만든다. 화면(docs/index.html)은 이 파일 하나만 읽는다."""
import csv
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from series import NEWS_MUST, PRESS, SERIES  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def pct(a, b):
    return None if a is None or b in (None, 0) else round((a / b - 1) * 100, 2)


def main():
    values = {}
    with (ROOT / "data" / "ecos.csv").open() as f:
        for r in csv.DictReader(f):
            values.setdefault(r["series"], {})[r["month"]] = float(r["value"])

    series = []
    for s in SERIES:
        v = values.get(s["id"], {})
        if not v:
            continue
        months = sorted(v)
        last = months[-1]
        y, m = int(last[:4]), int(last[5:])
        prev = f"{y if m > 1 else y - 1}-{(m - 1) or 12:02d}"
        yago = f"{y - 1}-{m:02d}"
        series.append({
            "id": s["id"], "name": s["name"], "unit": s["unit"], "core": s["core"],
            "points": [[k, v[k]] for k in months],
            "latest": {"month": last, "value": v[last],
                       "mom": pct(v[last], v.get(prev)), "yoy": pct(v[last], v.get(yago))},
        })

    news = {}
    for p in sorted((ROOT / "data" / "news").glob("*.json")):
        doc = json.loads(p.read_text())
        items = []
        for x in doc["items"]:
            if not re.search(NEWS_MUST.get(x["topic"], "."), x["title"]):
                continue  # 화면에는 제목에 지표 이름이 들어간 기사만
            host = re.sub(r"^(www|m)\.", "", x["link"].split("/")[2]) if "://" in x["link"] else ""
            items.append({**x, "press": PRESS.get(host, host)})
        news[doc["month"]] = items

    reports = []
    for p in sorted((ROOT / "reports").glob("[0-9][0-9][0-9][0-9]-[0-9][0-9].md"), reverse=True):
        text = p.read_text()
        title = re.search(r"^#\s+(.+)$", text, re.M)
        reports.append({"month": p.stem, "title": title.group(1) if title else p.stem,
                        "path": f"reports/{p.name}"})
        (ROOT / "docs" / "reports").mkdir(parents=True, exist_ok=True)
        (ROOT / "docs" / "reports" / p.name).write_text(text)

    out = {"series": series, "news": news, "reports": reports}
    (ROOT / "docs" / "data.json").write_text(json.dumps(out, ensure_ascii=False))
    print(f"docs/data.json: 지표 {len(series)}개, 뉴스 {sum(map(len, news.values()))}건, 브리핑 {len(reports)}편")


if __name__ == "__main__":
    main()

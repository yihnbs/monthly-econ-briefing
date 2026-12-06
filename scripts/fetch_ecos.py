"""ECOS에서 지표를 받아 data/ecos.csv를 새로 쓴다.

매번 최근 36개월을 통째로 다시 받는다. 한국은행은 잠정치를 나중에 고치기 때문에,
지난 달 값도 매번 최신 값으로 덮어쓴다(바뀐 값은 git 기록으로 남는다).

환경 변수: ECOS_API_KEY (GitHub 저장소 Secrets에 넣는다. 코드에 쓰지 않는다)
"""
import csv
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from series import SERIES  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "ecos.csv"
MONTHS = 36


def month_range(n):
    today = dt.date.today()
    end = today.replace(day=1)
    y, m = end.year, end.month - n
    while m <= 0:
        y, m = y - 1, m + 12
    return f"{y}{m:02d}", f"{end.year}{end.month:02d}"


def fetch(key, s, start, end):
    items = "/".join(s["items"])
    url = (f"https://ecos.bok.or.kr/api/StatisticSearch/{key}/json/kr/1/100/"
           f"{s['stat']}/M/{start}/{end}/{items}")
    with urllib.request.urlopen(url, timeout=30) as r:
        body = json.load(r)
    if "StatisticSearch" not in body:
        msg = body.get("RESULT", {}).get("MESSAGE", "알 수 없는 응답")
        raise RuntimeError(f"{s['id']}: {msg}")
    rows = []
    for row in body["StatisticSearch"]["row"]:
        if row.get("DATA_VALUE") in (None, ""):
            continue
        t = row["TIME"]
        rows.append((s["id"], f"{t[:4]}-{t[4:6]}", float(row["DATA_VALUE"])))
    return rows


def main():
    key = os.environ.get("ECOS_API_KEY")
    if not key:
        sys.exit("ECOS_API_KEY가 없어요. 저장소 Settings → Secrets에 넣어 주세요.")
    start, end = month_range(MONTHS)
    rows, failed = [], []
    for s in SERIES:
        try:
            got = fetch(key, s, start, end)
            rows += got
            print(f"{s['id']}: {len(got)}개월")
        except Exception as e:  # 한 지표가 실패해도 나머지는 저장
            failed.append(f"{s['id']} ({e})")
    if not rows:
        sys.exit("받은 값이 하나도 없어요: " + "; ".join(failed))
    # 받지 못한 지표는 기존 값을 유지한다
    if failed and OUT.exists():
        got_ids = {r[0] for r in rows}
        with OUT.open() as f:
            rows += [(r["series"], r["month"], float(r["value"]))
                     for r in csv.DictReader(f) if r["series"] not in got_ids]
    rows.sort()
    with OUT.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["series", "month", "value"])
        w.writerows(rows)
    print(f"저장: {OUT.relative_to(ROOT)} ({len(rows)}행)")
    if failed:
        print("실패(기존 값 유지): " + "; ".join(failed))


if __name__ == "__main__":
    main()

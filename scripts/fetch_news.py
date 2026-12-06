"""네이버 뉴스 검색 API로 지표 관련 기사를 모아 data/news/YYYY-MM.json에 쌓는다.

저작권 때문에 기사 본문·요약은 저장하지 않고 제목·링크·날짜·주제만 저장한다.
지난 35일 안의 기사만 모으고, 기사 날짜의 달 파일에 합친다(같은 링크는 한 번만).

환경 변수: NAVER_CLIENT_ID, NAVER_CLIENT_SECRET (GitHub Secrets)
"""
import datetime as dt
import email.utils
import html
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from series import NEWS_TOPICS  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "data" / "news"
DAYS = 35
KST = dt.timezone(dt.timedelta(hours=9))


def clean(t):
    return html.unescape(re.sub(r"<[^>]+>", "", t)).strip()


def search(cid, secret, query, start):
    q = urllib.parse.urlencode({"query": query, "display": 100, "start": start, "sort": "date"})
    req = urllib.request.Request(
        f"https://openapi.naver.com/v1/search/news.json?{q}",
        headers={"X-Naver-Client-Id": cid, "X-Naver-Client-Secret": secret})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r).get("items", [])


def main():
    cid, secret = os.environ.get("NAVER_CLIENT_ID"), os.environ.get("NAVER_CLIENT_SECRET")
    if not (cid and secret):
        sys.exit("NAVER_CLIENT_ID / NAVER_CLIENT_SECRET이 없어요. 저장소 Secrets에 넣어 주세요.")
    since = dt.datetime.now(KST) - dt.timedelta(days=DAYS)
    found = {}
    for topic, queries in NEWS_TOPICS.items():
        for query in queries:
            for start in (1, 101, 201):  # 최근 300건까지
                items = search(cid, secret, query, start)
                old = False
                for it in items:
                    when = email.utils.parsedate_to_datetime(it["pubDate"]).astimezone(KST)
                    if when < since:
                        old = True
                        continue
                    link = it.get("originallink") or it["link"]
                    found.setdefault(link, {"topic": topic, "date": when.strftime("%Y-%m-%d"),
                                            "title": clean(it["title"]), "link": link})
                if old or len(items) < 100:
                    break
    DIR.mkdir(parents=True, exist_ok=True)
    by_month = {}
    for it in found.values():
        by_month.setdefault(it["date"][:7], []).append(it)
    for ym, new in sorted(by_month.items()):
        path = DIR / f"{ym}.json"
        doc = json.loads(path.read_text()) if path.exists() else {
            "month": ym, "source": "네이버 뉴스 검색 API (제목·링크만 저장)", "items": []}
        have = {x["link"] for x in doc["items"]}
        add = [x for x in new if x["link"] not in have]
        doc["items"] = sorted(doc["items"] + add, key=lambda x: (x["topic"], x["date"]), reverse=False)
        path.write_text(json.dumps(doc, ensure_ascii=False, indent=1))
        print(f"{ym}: +{len(add)}건 (총 {len(doc['items'])}건)")


if __name__ == "__main__":
    main()

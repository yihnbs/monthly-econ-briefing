# 월간 경제지표 브리핑

한국은행 ECOS 지표와 관련 뉴스를 **매달 자동으로 모으고**, 지표가 **왜 움직였는지** 근거 기사와 함께 정리하는 프로젝트입니다.

👉 **대시보드**: https://yihnbs.github.io/monthly-econ-briefing/

## 무엇을 하나

| 단계 | 방법 | 자동 |
|---|---|---|
| 1. 지표 수집 | ECOS Open API로 최근 36개월을 매번 통째로 다시 받음 (잠정치 수정 반영) | ✅ 매달 22일 |
| 2. 뉴스 수집 | NAVER API HUB 뉴스 검색으로 4개 주제 기사의 제목·링크 저장. 제목에 지표 이름이 들어간 기사만 남김 (키가 없으면 건너뜀) | ✅ 매달 22일 |
| 3. 화면 갱신 | `docs/data.json` 생성 → GitHub Pages | ✅ |
| 4. 브리핑 작성 | 지표 변화를 기사 근거로 설명하고, 기사 수치와 ECOS 값을 대조 | ✍️ 직접 |

브리핑은 일부러 자동화하지 않았습니다. 기사마다 환율 기준(월평균·월말·특정일)이 다르고, 발표 당시 잠정치와 나중에 수정된 값이 섞여 있어서, **수치를 대조하고 근거를 고르는 판단**이 이 작업의 핵심이기 때문입니다.

## 지표

| 구분 | 지표 | ECOS 통계표 |
|---|---|---|
| 핵심 | 원/달러 환율(월평균) | 731Y004 |
| 핵심 | 수출물가지수 · 수입물가지수(원화) | 402Y014 · 401Y015 |
| 핵심 | 생산자물가지수(총지수) | 404Y014 |
| 보조 | 두바이유(월평균) | 902Y003 |
| 보조 | 생산자물가(농림수산품 · 전력·가스·수도) | 404Y014 |

보조 지표는 기사가 꼽은 원인(유가 급등, 추석 농축산물, 전기요금 감면 종료)을 통계로 확인하려고 추가했습니다. 지표를 늘리려면 `scripts/series.py`에 한 줄만 추가하면 됩니다.

## 폴더

```
data/ecos.csv          지표 값 (series, month, value)
data/news/YYYY-MM.json 뉴스 제목·링크 (본문은 저작권 때문에 저장하지 않음)
reports/YYYY-MM.md     월간 브리핑
scripts/               수집·화면 데이터 생성
docs/                  대시보드 (GitHub Pages)
```

## 직접 돌려 보기

```bash
export ECOS_API_KEY=...        # https://ecos.bok.or.kr/api 에서 발급
export NAVER_CLIENT_ID=... NAVER_CLIENT_SECRET=...   # NAVER API HUB(네이버 클라우드) Application 인증 정보
python scripts/fetch_ecos.py
python scripts/fetch_news.py
python scripts/build_site.py
```

외부 패키지 없이 파이썬 표준 라이브러리만 씁니다. 키는 GitHub 저장소 Secrets에 넣고 코드에는 쓰지 않습니다.

## 지난 작업

2026년 11월 첫 버전은 BigQuery(`briefing` 데이터셋)에 지표와 뉴스 803건을 적재하고, Gemini 임베딩으로 질문별 관련 기사를 `VECTOR_SEARCH`해 근거를 골랐습니다. 공개 레포로 옮기면서 매달 자동으로 돌아가도록 수집 부분을 가볍게 바꿨습니다.

---
자료: 한국은행 경제통계시스템(ECOS), NAVER API HUB 뉴스 검색

"""한국은행 ECOS에서 가져올 지표 목록.

지표를 늘리려면 여기에 한 줄만 추가하면 된다.
- stat: 통계표 코드, items: 항목 코드(ECOS 화면의 항목 순서대로), cycle: M(월)
"""

SERIES = [
    # 핵심 지표
    {"id": "fx", "name": "원/달러 환율(월평균)", "unit": "원",
     "stat": "731Y004", "items": ["0000001", "0000100"], "core": True},
    {"id": "export_price", "name": "수출물가지수(원화, 총지수)", "unit": "2020=100",
     "stat": "402Y014", "items": ["*AA", "W"], "core": True},
    {"id": "import_price", "name": "수입물가지수(원화, 총지수)", "unit": "2020=100",
     "stat": "401Y015", "items": ["*AA", "W"], "core": True},
    {"id": "ppi", "name": "생산자물가지수(총지수)", "unit": "2020=100",
     "stat": "404Y014", "items": ["*AA"], "core": True},
    # 원인을 설명하는 보조 지표
    {"id": "dubai", "name": "두바이유(월평균)", "unit": "달러/배럴",
     "stat": "902Y003", "items": ["010102"], "core": False},
    {"id": "ppi_agri", "name": "생산자물가(농림수산품)", "unit": "2020=100",
     "stat": "404Y014", "items": ["1AA"], "core": False},
    {"id": "ppi_util", "name": "생산자물가(전력·가스·수도·폐기물)", "unit": "2020=100",
     "stat": "404Y014", "items": ["4AA"], "core": False},
]

# 뉴스 주제와 네이버 검색어
NEWS_TOPICS = {
    "환율": ["원달러 환율", "환율 하락 원인", "환율 상승 원인"],
    "수출입물가": ["수입물가지수", "수출물가지수"],
    "생산자물가": ["생산자물가지수"],
    "유가·원자재": ["국제유가 물가", "원자재 가격 물가"],
}

# 제목에 이 말이 들어간 기사만 남긴다 (검색 API가 비슷한 단어만 있어도 돌려주기 때문)
NEWS_MUST = {
    "환율": r"환율|원/달러|원·달러|원달러|달러|원화|외환",
    "수출입물가": r"수입물가|수출물가|수출입물가|교역조건|수출물량",
    "생산자물가": r"생산자물가|PPI|도매물가",
    "유가·원자재": r"유가|두바이|WTI|브렌트|원유|원자재|국제상품|휘발유|석유",
}

# 링크 주소로 매체 이름 붙이기 (없으면 주소를 그대로 보여 줌)
PRESS = {
    "news.einfomax.co.kr": "연합인포맥스", "newsis.com": "뉴시스", "biz.heraldcorp.com": "헤럴드경제",
    "edaily.co.kr": "이데일리", "view.asiae.co.kr": "아시아경제", "news1.kr": "뉴스1", "sedaily.com": "서울경제",
    "fnnews.com": "파이낸셜뉴스", "newspim.com": "뉴스핌", "etoday.co.kr": "이투데이", "g-enews.com": "글로벌이코노믹",
    "yna.co.kr": "연합뉴스", "biz.sbs.co.kr": "SBS Biz", "ebn.co.kr": "EBN", "newsquest.co.kr": "뉴스퀘스트",
    "biz.newdaily.co.kr": "뉴데일리경제", "seoulfn.com": "서울파이낸스", "segyebiz.com": "세계비즈", "dailian.co.kr": "데일리안",
    "news.mtn.co.kr": "머니투데이방송", "nocutnews.co.kr": "노컷뉴스", "mt.co.kr": "머니투데이", "dt.co.kr": "디지털타임스",
    "econovill.com": "이코노믹리뷰", "khan.co.kr": "경향신문", "metroseoul.co.kr": "메트로서울", "ajunews.com": "아주경제",
    "businesspost.co.kr": "비즈니스포스트", "mk.co.kr": "매일경제", "hani.co.kr": "한겨레", "biz.chosun.com": "조선비즈",
    "hankookilbo.com": "한국일보", "donga.com": "동아일보", "joongang.co.kr": "중앙일보", "chosun.com": "조선일보",
    "hankyung.com": "한국경제", "news.kbs.co.kr": "KBS", "imnews.imbc.com": "MBC", "news.jtbc.co.kr": "JTBC",
    "yonhapnewstv.co.kr": "연합뉴스TV", "seoul.co.kr": "서울신문", "kmib.co.kr": "국민일보", "munhwa.com": "문화일보",
    "inews24.com": "아이뉴스24", "newsprime.co.kr": "프라임경제", "todaykorea.co.kr": "투데이코리아",
    "polinews.co.kr": "폴리뉴스", "ziksir.com": "직썰", "fntoday.co.kr": "파이낸셜투데이", "gukjenews.com": "국제뉴스",
}

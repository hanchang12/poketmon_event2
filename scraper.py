
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE = "https://pokemongolive.com"

def fetch_pokemongo_events():
    """
    포켓몬GO 공식 뉴스(ko) 목록에서 제목/날짜/링크 수집.
    페이지 구조 변화에 대비해 복수 셀렉터 전략 적용.
    """
    url = f"{BASE}/news?hl=ko"
    res = requests.get(url, timeout=15)
    res.raise_for_status()
    soup = BeautifulSoup(res.text, "html.parser")

    events = []

    # 전략 A: 카드형 아티클
    cards = soup.select("a.card, article a.card, .article-list a")
    for a in cards:
        href = a.get("href")
        if not href:
            continue
        link = urljoin(BASE, href)

        title_el = a.select_one(".title, .Card-title, .card__title, h3, h2")
        title = title_el.get_text(strip=True) if title_el else a.get_text(strip=True)
        date_el = a.select_one(".date, time, .Card-date")
        date = date_el.get_text(strip=True) if date_el else None

        if title and link:
            events.append({"title": title, "date": date, "link": link})

    # 전략 B: article 요소
    if not events:
        for art in soup.select("article"):
            a = art.find("a", href=True)
            if not a:
                continue
            link = urljoin(BASE, a["href"])
            title_el = art.find(["h2", "h3"])
            title = title_el.get_text(strip=True) if title_el else a.get_text(strip=True)
            date_el = art.find("time") or art.find(class_="date")
            date = date_el.get_text(strip=True) if date_el else None
            if title and link:
                events.append({"title": title, "date": date, "link": link})

    # 링크 기준 중복 제거
    uniq = {}
    for e in events:
        uniq[e["link"]] = e
    return list(uniq.values())

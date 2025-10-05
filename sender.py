
import os
import requests

API_BASE = os.getenv("KBOT_API_BASE", "https://api.kbotdocs.dev")
API_KEY  = os.getenv("KBOT_API_KEY",  "REPLACE_ME")  # Railway 변수로 설정하세요

def send_to_kakao(title: str, date: str, link: str, room: str):
    """
    RhinoBot/KBotDocs 스타일 메시지 전송
    """
    url = f"{API_BASE}/message"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    text = f"📢 {title}\n" + (f"🗓️ {date}\n" if date else "") + f"🔗 {link}"
    payload = {
        "room": room,
        "text": text
    }
    resp = requests.post(url, json=payload, headers=headers, timeout=15)
    resp.raise_for_status()
    return True

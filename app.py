
import os
from flask import Flask, jsonify
from scraper import fetch_pokemongo_events
from store import SentStore
from sender import send_to_kakao

app = Flask(__name__)

ROOM = os.getenv("KBOT_ROOM", "포켓몬GO 이벤트방")
SEND_ENABLED = os.getenv("SEND_ENABLED", "true").lower() == "true"
DB_PATH = os.getenv("DB_PATH", "data.db")

store = SentStore(DB_PATH)

@app.route("/")
def root():
    return "OK - pokemongo_event_bot"

@app.route("/health")
def health():
    return jsonify({"ok": True})

@app.route("/cron")
def cron():
    events = fetch_pokemongo_events()
    new_events = [e for e in events if not store.is_sent(e["link"])]

    sent_count = 0
    if SEND_ENABLED:
        for e in new_events:
            send_to_kakao(
                title=e["title"],
                date=e.get("date"),
                link=e["link"],
                room=ROOM
            )
            store.mark_sent(e["link"])
            sent_count += 1

    return jsonify({
        "fetched": len(events),
        "new": len(new_events),
        "sent": sent_count,
        "send_enabled": SEND_ENABLED
    })

if __name__ == "__main__":
    port = int(os.getenv("PORT", "8080"))
    app.run(host="0.0.0.0", port=port)

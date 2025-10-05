
# pokemongo_event_bot

포켓몬GO 공식 뉴스(한국어)에서 이벤트 글을 수집해 카카오톡 방으로 자동 발송하는 Flask 웹앱입니다.
Railway에 배포하고, UptimeRobot/GitHub Actions로 `/cron` 엔드포인트를 주기 호출하면 자동화됩니다.

## 파일 구성
- `app.py` : Flask 서버 및 `/cron` 엔드포인트
- `scraper.py` : 포켓몬GO 뉴스 크롤러
- `sender.py` : RhinoBot/KBotDocs API로 메시지 전송
- `store.py` : SQLite로 링크 중복 전송 방지
- `requirements.txt`, `Procfile`

## 환경변수
- `KBOT_API_KEY` : kbotdocs.dev API 키
- `KBOT_ROOM` : 카카오톡 방 이름(또는 플랫폼이 요구하는 식별자)
- `KBOT_API_BASE` : 기본 `https://api.kbotdocs.dev`
- `SEND_ENABLED` : `true`/`false` (테스트 중이면 false)
- `DB_PATH` : `data.db`
- `PORT` : `8080`

## 로컬 실행
```bash
python -m venv .venv && source .venv/bin/activate  # (Windows: .venv\Scripts\activate)
pip install -r requirements.txt
export KBOT_API_KEY=REPLACE_ME
export SEND_ENABLED=false
python app.py
# http://localhost:8080/ , /health , /cron 확인
```

## 배포 (Railway)
1. 이 저장소를 GitHub에 푸시
2. Railway > New Project > Deploy from GitHub Repo
3. Variables에 환경변수 설정(KBOT_API_KEY, KBOT_ROOM, SEND_ENABLED 등)
4. 배포 후 `/health`, `/cron` 엔드포인트 확인

## 스케줄링
- UptimeRobot에서 `https://<your-railway-domain>/cron` 주기 호출
- 또는 GitHub Actions로 curl 호출 워크플로우 구성

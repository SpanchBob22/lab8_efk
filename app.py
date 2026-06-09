import urllib.request
import json
from datetime import datetime, timezone

FLUENTD_URL = 'http://localhost:8081/app.logs'

def send_log(level, message_text):
    log_data = {
        "level": level,
        "service": "console_app",
        "message": message_text,
        "timestamp": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    }
    
    try:
        req = urllib.request.Request(FLUENTD_URL, method='POST')
        req.add_header('Content-Type', 'application/json')
        data = json.dumps(log_data).encode('utf-8')
        urllib.request.urlopen(req, data=data)
        print(f"[OK] Лог рівня {level} відправлено.")
    except Exception as e:
        print(f"[ERROR] Помилка відправки: {e}")

if __name__ == '__main__':
    print("Імітатор мікросервісу запущено")
    levels = {"1": "INFO", "2": "WARN", "3": "ERROR"}
    
    while True:
        choice = input("Ваш вибір (1-INFO, 2-WARN, 3-ERROR, 0-Вихід): ").strip()
        if choice == '0':
            break
        elif choice in levels:
            msg = input("Введіть текст події: ").strip()
            if msg:
                send_log(levels[choice], msg)

# notify.py
# Posts the punch result to a Discord webhook (same embed style as the krypto deploy-notify.js).
# Config in .env: DISCORD_WEBHOOK_URL (required to send), DISCORD_USERNAME (optional).
# Never raises and never prints the webhook URL: a notification failure must not hide the punch result.

import json
import os
import re
import socket
import sys
import uuid
import urllib.request
from datetime import datetime

WEBHOOK_RE = re.compile(r"https://(?:discord(?:app)?\.com)/api/webhooks/\S+", re.I)


def _label(now):
    minutes = now.hour * 60 + now.minute
    if minutes < 11 * 60:
        return "Entrada"
    if minutes < 12 * 60 + 30:
        return "Saída para almoço"
    if minutes < 15 * 60:
        return "Volta do almoço"
    return "Saída"


def _truncate(text, limit):
    return text if len(text) <= limit else text[: limit - 1] + "…"


def _redact(text, password):
    text = WEBHOOK_RE.sub("[webhook]", text)
    return text.replace(password, "[redacted]") if password else text


def send(ok, error="", screenshot=None, password="", test=False):
    url = os.getenv("DISCORD_WEBHOOK_URL", "")
    if not url:
        return

    now = datetime.now()
    label = _label(now)
    fields = [
        {"name": "Horário", "value": now.strftime("%d/%m/%Y %H:%M:%S"), "inline": True},
        {"name": "Host", "value": socket.gethostname(), "inline": True},
    ]
    if not ok and error:
        tail = _truncate(_redact(error, password).replace("```", "'''"), 990)
        fields.append({"name": "Erro", "value": f"```\n{tail}\n```", "inline": False})
        fields.append({"name": "Log", "value": "~/oowlish-ponto/logs/ponto.log", "inline": False})

    embed = {
        "title": f"{'✅' if ok else '❌'} PONTO — {label} {'registrada' if ok else 'FALHOU'}",
        "description": "Ponto batido no TimeTrex." if ok else "O ponto NÃO foi batido. Bata manualmente.",
        "color": 0x3498DB if test else 0x2ECC71 if ok else 0xE74C3C,
        "fields": fields,
        "footer": {"text": "oowlish-ponto"},
        "timestamp": datetime.utcnow().isoformat() + "Z",
    }
    if test:
        embed["title"] = "🧪 PONTO — teste de notificação"
        embed["description"] = "Teste do webhook: login e Timesheet OK, nenhum ponto foi batido."
    payload = {
        "username": _truncate(os.getenv("DISCORD_USERNAME") or "Ponto Oowlish", 80),
        "allowed_mentions": {"parse": []},
        "embeds": [embed],
    }

    try:
        if screenshot:
            embed["image"] = {"url": "attachment://ponto.png"}
            boundary = uuid.uuid4().hex
            body = (
                f"--{boundary}\r\nContent-Disposition: form-data; name=\"payload_json\"\r\n"
                f"Content-Type: application/json\r\n\r\n{json.dumps(payload)}\r\n"
                f"--{boundary}\r\nContent-Disposition: form-data; name=\"files[0]\"; filename=\"ponto.png\"\r\n"
                f"Content-Type: image/png\r\n\r\n"
            ).encode() + screenshot + f"\r\n--{boundary}--\r\n".encode()
            content_type = f"multipart/form-data; boundary={boundary}"
        else:
            body = json.dumps(payload).encode()
            content_type = "application/json"

        req = urllib.request.Request(
            url,
            data=body,
            method="POST",
            # Discord's edge rejects the default Python-urllib user agent.
            headers={"Content-Type": content_type, "User-Agent": "oowlish-ponto (notify.py, 1.0)"},
        )
        urllib.request.urlopen(req, timeout=15).close()
    except Exception as exc:  # noqa: BLE001 - notification is best effort
        print(f"notify: Discord delivery failed: {_redact(str(exc), password)}", file=sys.stderr)

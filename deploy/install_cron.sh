#!/usr/bin/env bash
# Installs the punch schedule in the user's crontab (Mon-Fri, Sao Paulo time).
# Idempotent: lines tagged "# oowlish-ponto" are replaced, every other cron entry is kept.
# Remove the schedule with:  bash deploy/install_cron.sh --remove
set -euo pipefail

APP_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TAG="# oowlish-ponto"
RUN="cd $APP_DIR && TZ=America/Sao_Paulo .venv/bin/python main.py >> logs/ponto.log 2>&1"

# The VM runs in UTC and Ubuntu's cron ignores CRON_TZ, so the schedule is
# written in UTC, converted from Sao Paulo time (UTC-3, no daylight saving since 2019):
#   08:50 BRT = 11:50 UTC | 12:00 = 15:00 | 13:00 = 16:00 | 18:00 = 21:00
NEW_JOBS="50 11 * * 1-5 $RUN $TAG
0 15 * * 1-5 $RUN $TAG
0 16 * * 1-5 $RUN $TAG
0 21 * * 1-5 $RUN $TAG"

current="$(crontab -l 2>/dev/null | grep -vF "$TAG" || true)"

if [ "${1:-}" = "--remove" ]; then
  printf '%s\n' "$current" | crontab -
  echo "Agendamento oowlish-ponto removido."
else
  printf '%s\n%s\n' "$current" "$NEW_JOBS" | sed '/^$/d' | crontab -
  echo "Agendamento oowlish-ponto instalado:"
  crontab -l | grep -F "$TAG"
fi

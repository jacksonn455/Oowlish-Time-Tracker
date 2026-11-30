# main.py

import os
import sys
import traceback
from datetime import datetime

from dotenv import load_dotenv

import notify

# override=True: on Linux the USER variable already exists (the system user, e.g. "ubuntu"),
# and without override the value from .env would be ignored.
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"), override=True)


class ConfigError(ValueError):
    pass


def log(msg):
    print(f"{datetime.now().isoformat(timespec='seconds')} {msg}", flush=True)


def screenshot(driver):
    try:
        return driver.get_screenshot_as_png()
    except Exception:  # noqa: BLE001 - the browser may already be gone
        return None


def start():
    usuario = os.getenv("USER")
    senha = os.getenv("PASSWORD")

    if not usuario or not senha:
        raise ConfigError("Erro: USER e PASSWORD devem estar definidos no arquivo .env")

    # Imported here so the browser only starts after the credentials are validated.
    from driver import driver
    from Ponto import Ponto

    try:
        step = Ponto(driver, usuario, senha)
        step.logar()
        step.ir_para_ponto()
        step.bater_ponto()
        log("Ponto registrado com sucesso")
        notify.send(True, screenshot=screenshot(driver), password=senha)
    except Exception:
        notify.send(False, error=traceback.format_exc(limit=3), screenshot=screenshot(driver), password=senha)
        raise
    finally:
        driver.quit()


if __name__ == "__main__":
    log("Iniciando batida de ponto")
    try:
        start()
    except ConfigError as exc:
        log(f"FALHA ao bater ponto: {exc}")
        notify.send(False, error=str(exc))
        sys.exit(1)
    except Exception:
        log("FALHA ao bater ponto")
        traceback.print_exc()
        sys.exit(1)

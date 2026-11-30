# main.py

import os
import sys
import traceback
from datetime import datetime

from dotenv import load_dotenv

# override=True: on Linux the USER variable already exists (the system user, e.g. "ubuntu"),
# and without override the value from .env would be ignored.
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"), override=True)


def log(msg):
    print(f"{datetime.now().isoformat(timespec='seconds')} {msg}", flush=True)


def start():
    usuario = os.getenv("USER")
    senha = os.getenv("PASSWORD")

    if not usuario or not senha:
        raise ValueError("Erro: USER e PASSWORD devem estar definidos no arquivo .env")

    # Imported here so the browser only starts after the credentials are validated.
    from driver import driver
    from Ponto import Ponto

    try:
        step = Ponto(driver, usuario, senha)
        step.logar()
        step.ir_para_ponto()
        step.bater_ponto()
        log("Ponto registrado com sucesso")
    finally:
        driver.quit()


if __name__ == "__main__":
    log("Iniciando batida de ponto")
    try:
        start()
    except Exception:
        log("FALHA ao bater ponto")
        traceback.print_exc()
        sys.exit(1)

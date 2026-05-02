# main.py

import os
from dotenv import load_dotenv
from driver import driver
from Ponto import Ponto

load_dotenv()

def start():
    usuario = os.getenv("USER")
    senha = os.getenv("PASSWORD")

    if not usuario or not senha:
        raise ValueError("Erro: USER e PASSWORD devem estar definidos no arquivo .env")

    step = Ponto(driver, usuario, senha,)
    step.logar()
    step.ir_para_ponto()
    step.bater_ponto()
if __name__ == "__main__":
    start()
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class Ponto:
    def __init__(self, driver, user, password,):
        self.driver = driver
        self.user = user
        self.password = password

    def __str__(self):
        return str(self.driver)

    def logar(self):
        print('PAGINA INICIAL')
        self.driver.get("http://timetrex.oowlish.com/interface/html5/#!m=Login")
        time.sleep(1)

        print('     Inserindo usuario e senha')

        usuario = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.ID, "user_name"))
        )
        usuario.send_keys(self.user)

        senha = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.ID, "password"))
        )
        senha.send_keys(self.password)

        botao = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.ID, "login_btn"))
        )
        botao.click()

    def ir_para_ponto(self):
        print('NAVEGANDO ATÉ PONTO')
        time.sleep(1)
        attendance_menu = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.ID, "main-menu-link-attendance_menu"))
        )
        attendance_menu.click()

        timesheet_menu = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.ID, "main-menu-link-TimeSheet"))
        )
        timesheet_menu.click()

    def bater_ponto(self):
        print('BATER PONTO')
        time.sleep(1)

        botao_in_out = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.ID, "context-button-in_out"))
        )
        botao_in_out.click()
        self.clicar_save_por_imagem()

    def clicar_save_por_imagem(self):
        time.sleep(2)

        save_btn = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.ID, "context-button-save"))
        )
        save_btn.click()
        # Give TimeTrex time to persist the punch before the browser is closed.
        time.sleep(5)
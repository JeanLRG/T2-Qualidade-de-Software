"""
Trabalho #2 – Qualidade de Software
Testes Selenium no site: https://www.epfl.ch/en/
Aluno: Jean Lucas Righi Guerra

20 itens testados com uso de seletores ID, CSS e XPath.
Navegador: Opera GX
"""

import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

BASE_URL = "https://www.epfl.ch/en/"
OPERA_GX_PATH = r"C:\Users\jeanr\AppData\Local\Programs\Opera GX\opera.exe"
CHROMEDRIVER_PATH = r"C:\Users\jeanr\OneDrive\Área de Trabalho\Estudo\Qualidade de Software\chromedriver-win64\chromedriver.exe"


@pytest.fixture(scope="class")
def driver():
    options = Options()
    options.binary_location = OPERA_GX_PATH
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--start-maximized")

    service = Service(executable_path=CHROMEDRIVER_PATH)
    d = webdriver.Chrome(service=service, options=options)
    d.get(BASE_URL)
    time.sleep(4)
    yield d
    d.quit()


@pytest.mark.usefixtures("driver")
class TestEPFL:

    # ── ITEM 1 — Seletor: XPath ───────────────
    def test_01_titulo_da_pagina(self, driver):
        """Verifica se o título da página contém 'EPFL'"""
        assert "EPFL" in driver.title

    # ── ITEM 2 — Seletor: CSS ─────────────────
    def test_02_logo_epfl_presente(self, driver):
        """Verifica se o logo da EPFL está no header"""
        logos = driver.find_elements(By.CSS_SELECTOR, "img[alt*='EPFL']")
        assert len(logos) > 0, "Nenhuma imagem com alt contendo 'EPFL' encontrada."

    # ── ITEM 3 — Seletor: XPath ───────────────
    def test_03_menu_navegacao_principal(self, driver):
        """Verifica se o menu de navegação principal existe e tem itens"""
        items = driver.find_elements(By.XPATH, "//nav//a")
        assert len(items) > 0

    # ── ITEM 4 — Seletor: CSS ─────────────────
    def test_04_menu_link_about(self, driver):
        """Verifica se o link 'About' está presente na página."""
        links = driver.find_elements(By.CSS_SELECTOR, "a[href='https://www.epfl.ch/about/']")
        assert len(links) > 0, "Link About não encontrado."

    # ── ITEM 5 — Seletor: XPath ───────────────
    def test_05_barra_de_busca_presente(self, driver):
        """Verifica se o campo de busca existe na página."""
        inputs = driver.find_elements(By.XPATH, "//input[@type='search' or @type='text']")
        assert len(inputs) > 0

    # ── ITEM 6 — Seletor: CSS ─────────────────
    def test_06_toggle_barra_de_busca(self, driver):
        """Verifica se existe algum link âncora (#) na página."""
        toggle = driver.find_elements(By.CSS_SELECTOR, "a[href='#']")
        assert len(toggle) > 0

    # ── ITEM 7 — Seletor: XPath ───────────────
    def test_07_seletor_idioma_presente(self, driver):
        """Verifica se links de troca de idioma estão presentes."""
        lang_links = driver.find_elements(
            By.XPATH, "//a[contains(@href, 'epfl.ch/fr') or contains(@href, 'epfl.ch/de')]"
        )
        assert len(lang_links) > 0, "Links de idioma não encontrados."

    # ── ITEM 8 — Seletor: CSS ─────────────────
    def test_08_link_versao_francesa(self, driver):
        """Verifica se o link para versão francesa está presente."""
        links = driver.find_elements(By.CSS_SELECTOR, "a[href='https://www.epfl.ch/fr/']")
        assert len(links) > 0, "Link versão francesa não encontrado."

    # ── ITEM 9 — Seletor: XPath ───────────────
    def test_09_secao_latest_news(self, driver):
        """Verifica se a seção 'Latest news' existe na homepage."""
        headings = driver.find_elements(
            By.XPATH,
            "//h2[contains(translate(text(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'latest news') or contains(translate(text(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'news')]"
        )
        assert len(headings) > 0, "Seção de notícias não encontrada."

    # ── ITEM 10 — Seletor: CSS ────────────────
    def test_10_cards_de_noticias_clicaveis(self, driver):
        """Verifica se há cards de notícias com links clicáveis."""
        links = driver.find_elements(By.CSS_SELECTOR, "a[href*='actu.epfl.ch/news']")
        assert len(links) > 0
        assert links[0].get_attribute("href").startswith("https://")

    # ── ITEM 11 — Seletor: XPath ──────────────
    def test_11_secao_highlights(self, driver):
        """Verifica se a seção 'Highlights' está presente."""
        headings = driver.find_elements(
            By.XPATH,
            "//h2[contains(translate(text(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'highlights')]"
        )
        assert len(headings) > 0, "Seção Highlights não encontrada."

    # ── ITEM 12 — Seletor: CSS ────────────────
    def test_12_secao_about_homepage(self, driver):
        """Verifica se o link da seção About existe na homepage."""
        links = driver.find_elements(By.CSS_SELECTOR, "a[href='https://www.epfl.ch/about/']")
        assert len(links) >= 1

    # ── ITEM 13 — Seletor: XPath ──────────────
    def test_13_link_schools_and_colleges(self, driver):
        """Verifica se o link Schools and Colleges está presente."""
        links = driver.find_elements(
            By.XPATH, "//a[contains(@href, 'schools')]"
        )
        assert len(links) > 0, "Link Schools não encontrado."

    # ── ITEM 14 — Seletor: CSS ────────────────
    def test_14_secao_missions(self, driver):
        """Verifica se links das missões estão presentes."""
        links = driver.find_elements(
            By.CSS_SELECTOR,
            "a[href*='education'], a[href*='research'], a[href*='innovation']"
        )
        assert len(links) >= 1, "Links de missões não encontrados."

    # ── ITEM 15 — Seletor: XPath ──────────────
    def test_15_card_education_missions(self, driver):
        """Verifica se o link do card Education existe."""
        links = driver.find_elements(By.XPATH, "//a[contains(@href,'epfl.ch/education')]")
        assert len(links) > 0, "Link Education não encontrado."

    # ── ITEM 16 — Seletor: CSS ────────────────
    def test_16_card_research_missions(self, driver):
        """Verifica se o link de Research está na página."""
        links = driver.find_elements(By.CSS_SELECTOR, "a[href*='epfl.ch/research']")
        assert len(links) > 0, "Link Research não encontrado."

    # ── ITEM 17 — Seletor: XPath ──────────────
    def test_17_secao_eventos_memento(self, driver):
        """Verifica se há links para o EPFL Memento (eventos)."""
        links = driver.find_elements(By.XPATH, "//a[contains(@href,'memento.epfl.ch')]")
        assert len(links) > 0

    # ── ITEM 18 — Seletor: CSS ────────────────
    def test_18_footer_presente(self, driver):
        """Verifica se o footer está presente na página."""
        footers = driver.find_elements(By.CSS_SELECTOR, "footer")
        assert len(footers) > 0, "Footer não encontrado."

    # ── ITEM 19 — Seletor: XPath ──────────────
    def test_19_links_redes_sociais_footer(self, driver):
        """Verifica se os links das redes sociais estão presentes."""
        for rede in ["facebook", "instagram", "linkedin", "youtube"]:
            links = driver.find_elements(By.XPATH, f"//a[contains(@href,'{rede}')]")
            assert len(links) > 0, f"Link para {rede} não encontrado."

    # ── ITEM 20 — Seletor: CSS ────────────────
    def test_20_link_privacy_policy_footer(self, driver):
        """Verifica se o link de Privacy Policy está presente."""
        links = driver.find_elements(By.CSS_SELECTOR, "a[href*='privacy']")
        assert len(links) > 0, "Link Privacy Policy não encontrado."
        assert "privacy" in links[0].get_attribute("href").lower()
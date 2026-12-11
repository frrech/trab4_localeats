import os
import re

import pytest
from playwright.sync_api import Page, expect


BASE_URL = "https://local-eats-unisenac.vercel.app/"
EMAIL = os.getenv("LOCALEATS_EMAIL") or "tester2000@outlook.com"
PASSWORD = os.getenv("LOCALEATS_PASSWORD") or "T3sTer2000!"
SEARCH_QUERY = os.getenv("LOCALEATS_QUERY", "sabor")


@pytest.mark.skipif(
    not EMAIL or not PASSWORD,
    reason="Defina LOCALEATS_EMAIL e LOCALEATS_PASSWORD para executar o teste funcional.",
)
def test_pesquisar_restaurante(page: Page):
    page.goto(BASE_URL)
    page.get_by_placeholder("teste@teste.com").fill(EMAIL)
    page.get_by_placeholder("Sua senha secreta").fill(PASSWORD)
    page.get_by_role("button", name="Entrar").last.click()

    campo_busca = page.get_by_placeholder(
        re.compile(r"buscar|pesquisar|restaurante", re.IGNORECASE)
    ).first
    expect(campo_busca).to_be_visible()
    campo_busca.fill(SEARCH_QUERY)
    campo_busca.press("Enter")

    expect(page.get_by_text(SEARCH_QUERY, exact=False).first).to_be_visible()

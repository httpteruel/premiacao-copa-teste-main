import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

URL_BASE = "https://marceloterencianiifpr.github.io/premiacao-copa/"

@pytest.fixture(scope="session")
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")  
    navegador = webdriver.Chrome(options=options)
    yield navegador
    navegador.quit()


casos_premiacao = [
    ("1", "US$ 50 milhões"),
    ("2", "US$ 33 milhões"),
    ("3", "US$ 29 milhões"),
]

casos_premiacao.extend([(str(pos), "US$ 19 milhões") for pos in range(5, 9)])
casos_premiacao.extend([(str(pos), "US$ 15 milhões") for pos in range(9, 16)])
casos_premiacao.extend([(str(pos), "US$ 11 milhões") for pos in range(17, 32)])
casos_premiacao.extend([(str(pos), "US$ 9 milhões") for pos in range(33, 48)])

@pytest.mark.parametrize("colocacao, premiacao_esperada", casos_premiacao)
def test_deve_exibir_premiacao_correta_por_colocacao(driver, colocacao, premiacao_esperada):
    driver.get(URL_BASE)
    
    campo = driver.find_element(By.ID, "colocacao")
    botao = driver.find_element(By.ID, "btn-calcular")
    
    campo.clear()
    campo.send_keys(colocacao)
    botao.click()
    time.sleep(0.5) 

    premiacao = driver.find_element(By.ID, "premiacao")
    assert  premiacao.text == premiacao_esperada


@pytest.mark.parametrize("entrada_invalida", ["ABC", "0", "-1", "49", ""])
def test_deve_tratar_entradas_invalidas(driver, entrada_invalida):
    driver.get(URL_BASE)
    
    campo = driver.find_element(By.ID, "colocacao")
    botao = driver.find_element(By.ID, "btn-calcular")
    
    campo.clear()
    campo.send_keys(entrada_invalida)
    botao.click()
    time.sleep(0.5)
    
    premiacao = driver.find_element(By.ID, "premiacao")
    assert "Erro" in  premiacao.text or premiacao.text == ""
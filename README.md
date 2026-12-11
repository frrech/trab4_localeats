# Atividade 4 - Testes Automatizados do LocalEats
Endereço: https://local-eats-unisenac.vercel.app/
Feito por: Francisco Rech

**Objetivo:** 
Implementar e executar testes automatizados relacionados ao domínio do LocalEats, aplicando: 
- testes unitários; 
- desenvolvimento orientado a testes, TDD; 
- testes funcionais com Playwright; 
- assertions; 
- execução automatizada com pytest; 
- registro dos resultados em relatório

## Parte 1 - Testes unitários

Implemente a função:
`calcular_desconto(valor_pedido)`

A função deverá seguir estas regras:
- pedidos abaixo de R$ 100,00 não recebem desconto;
- pedidos de R$ 100,00 ou mais recebem 10% de desconto;
- a função retorna o valor do desconto, não o valor final do pedido;
- valores negativos geram ValueError.

**Exemplos:**

```python
calcular_desconto(50)   # 0
calcular_desconto(100)  # 10.0
calcular_desconto(250)  # 25.0
```

**TDD de Francisco**
1. Regra escolhida: 2 - calcular desconto do pedido;
2. Primeiro teste escrito: test_calcula_desconto;
3. Por que o teste falhou inicialmente: o teste esperava um valor de acordo com a parametrização: usou como parâmetro 50, esperava que a função retornasse 0, recebeu 5;
4. Implementação mínima realizada: uma operação condicional que retorna 0 se o valor for menor que 100;
5. Segundo teste escrito: test_calcula_desconto_rejeita_valor_negativo;
6. Melhoria ou refatoração realizada: condição valida o parâmetro recebido e retorna uma exceção caso o valor for negativo;

## Parte 2 - Testes funcionais com Playwright

Requisitos do teste funcional

O teste funcional deverá:
- acessar o LocalEats;
- realizar pelo menos uma interação pela interface;
- utilizar locators do Playwright;
- possuir pelo menos duas assertions;
- verificar resultados observáveis;
- não utilizar time.sleep;
- ser executado com pytest;

**Teste:** pesquisar um restaurante

## Identificação das responsabilidades

| ID   | Tipo      | Comportamento verificado | Arquivo e função |
| ---- | --------- | ------------------------ | ---------------- |
| TU01 | Unitário  | Valor mínimo e cálculo do desconto | `tests/test_regras.py::test_calcula_desconto` |
| TU02 | Unitário  | Valor negativo gera ValueError | `tests/test_regras.py::test_calcula_desconto_rejeita_valor_negativo` |
| TF03 | Funcional | Pesquisar um restaurante | `tests/test_localeats.py::test_pesquisar_restaurante` |

## Configuração e execução

Instale as dependências e o navegador Chromium do Playwright:

```powershell
python -m pip install -r requirements.txt
python -m playwright install chromium
```

O teste funcional requer uma conta de teste já existente no LocalEats. Configure as credenciais no PowerShell antes de executá-lo; não as salve no repositório:

```powershell
$env:LOCALEATS_EMAIL = "seu-email-de-teste"
$env:LOCALEATS_PASSWORD = "sua-senha-de-teste"
$env:LOCALEATS_QUERY = "pizza"
```

Sem `LOCALEATS_EMAIL` e `LOCALEATS_PASSWORD`, o teste funcional usará valores de uma conta dummy já gerada. O comando para executar os testes e salvar o relatório está abaixo.

## Relatório da execução

Depois de concluir a atividade, execute todos os testes com o seguinte comando no PowerShell:

```powershell
python -m pytest -v | Tee-Object -FilePath relatorio-pytest.txt
```
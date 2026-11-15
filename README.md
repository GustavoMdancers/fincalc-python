# FinCalc (`fincalc-python`)

Sistema de cálculos financeiros em Python com foco em operações financeiras comuns, validação de entradas e pipeline de integração contínua (CI).

## Funcionalidades

O módulo [`fincalc.py`](fincalc.py) disponibiliza as seguintes funções:

- **`calcular_juros_simples(capital, taxa_anual, anos)`**: calcula o montante final obtido por juros simples.
- **`calcular_juros_compostos(capital, taxa_anual, anos)`**: calcula o montante final obtido por juros compostos.
- **`calcular_aposentadoria(patrimonio_atual, aporte_mensal, anos, taxa_anual)`**: calcula o patrimônio acumulado para aposentadoria com aportes mensais.
- **`calcular_irrf(salario_bruto)`**: calcula o valor simplificado do Imposto de Renda Retido na Fonte (IRRF) por faixas salariais.
- **`calcular_valor_futuro(aporte_mensal, taxa_mensal, meses)`**: calcula o valor futuro acumulado com aportes mensais recorrentes.
- **`calcular_margem_liquida(receita_total, custos_totais, impostos_despesas=0.0)`**: calcula a margem de lucro líquida percentual de uma operação.
- **`calcular_lucro_liquido(receita_total, custos_totais, impostos_despesas=0.0)`**: retorna uma tupla `(lucro_liquido, margem_operacional)`.
- **`calcular_rendimento_real(rendimento_nominal_pct, inflacao_pct)`**: calcula o rendimento real ajustado pela inflação utilizando a fórmula de Fisher.
- **`calcular_parcela_price(valor_emprestimo, taxa_mensal, meses)`**: calcula o valor da parcela fixa em um financiamento pela Tabela Price.
- **`calcular_depreciacao_linear(valor_inicial, valor_residual, vida_util_anos)`**: calcula a depreciação anual linear de um ativo corporativo.
- **`converter_taxa_anual_para_mensal(taxa_anual)`**: converte uma taxa de juros anual equivalente para taxa mensal.

## Estrutura do Projeto

```text
fincalc-python/
├── .github/workflows/ci.yml   # Pipeline de CI (lint, segurança, testes e cobertura)
├── tests/                     # Testes unitários em pytest
│   ├── test_base_funcoes.py
│   ├── test_conversao_taxa.py
│   ├── test_depreciacao.py
│   ├── test_irrf.py
│   ├── test_juros_compostos.py
│   ├── test_margem_liquida.py
│   ├── test_price.py
│   ├── test_rendimento_real.py
│   └── test_valor_futuro.py
├── .flake8                    # Configuração do Flake8 (max-line-length = 88)
├── fincalc.py                 # Implementação das funções financeiras
├── requirements.txt           # Dependências de desenvolvimento e testes
└── LICENSE                    # Licença MIT
```

## Pré-requisitos e Instalação

O projeto utiliza **Python 3.11** no pipeline de CI.

1. Clone o repositório e acesse a pasta do projeto:

   ```bash
   git clone <url-do-repositorio>
   cd fincalc-python
   ```

2. (Opcional) Crie e ative um ambiente virtual:

   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/macOS
   venv\Scripts\activate     # Windows
   ```

3. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

## Como Usar

Você pode executar o script diretamente para rodar os exemplos demonstrativos embutidos:

```bash
python fincalc.py
```

Ou importar as funções em outro arquivo Python:

```python
from fincalc import (
    calcular_juros_compostos,
    calcular_parcela_price,
    converter_taxa_anual_para_mensal,
)

montante = calcular_juros_compostos(1000.0, 5.0, 2)
parcela = calcular_parcela_price(10000.0, 1.5, 12)
taxa_mensal = converter_taxa_anual_para_mensal(12.0)
```

## Qualidade de Código e Testes

O workflow definido em [`.github/workflows/ci.yml`](.github/workflows/ci.yml) executa automaticamente a cada `push` na branch `main`:

- **Validação de sintaxe**:

  ```bash
  python -m py_compile fincalc.py
  python -m py_compile tests/test_*.py
  ```

- **Análise estática de estilo (Flake8)**:

  ```bash
  flake8 fincalc.py tests/
  ```

- **Auditoria de segurança (Bandit)**:

  ```bash
  bandit -r fincalc.py
  ```

- **Testes unitários e cobertura (Pytest)**:

  ```bash
  python -m pytest tests/ -v --cov=fincalc --cov-report=term-missing --cov-report=html:coverage_report
  ```

## Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

# Classificação de Aprovação de Empréstimos

Predict loan approval with a random forest and report class-specific errors.

## Run locally

Use Python 3.12 in a virtual environment.

```sh
python -m pip install -r requirements.txt
python analyze.py
python analyze.py path/to/data.csv
```

The default run uses a reproducible demo dataset. Pass a CSV to replace it. Required target column(s) loan_status. All remaining columns become predictors. Demo features include person_age person_income loan_amnt loan_int_rate credit_score.

Results are written to `output/`. Synthetic examples illustrate the technique only. Do not use demo results to make real-world decisions.

## Project structure

Label validation lives in `analysis/domain.py`. The workflow accepts a data source, a training function and a reporting adapter. The CLI connects them and accepts an optional --output directory.

## Verification

Run `python -m unittest discover -s tests` and `python analyze.py` from the repository root.

<!-- fluxo -->
## Análise com dados de demonstração

A floresta aleatória classifica os exemplos a partir de renda, valor solicitado e outras variáveis. A matriz permite contar os erros de cada classe no conjunto de teste.

Execute `python analyze.py` sem argumentos para usar a amostra incluída ou gerada pelo projeto. A execução produz `output/evaluation.png` e grava o resumo em `output/summary.csv`.

**1. Matriz de confusão das solicitações de exemplo**

![Matriz de confusão das solicitações de exemplo](docs/fluxo/1.png)
<!-- /fluxo -->

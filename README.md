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

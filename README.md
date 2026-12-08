# testing_hw_6

Домашнее задание 6 по статическому анализу и CI

## Материалы

- [Аналитический отчёт](reports/report.md)
- [Результаты локальной проверки](reports/static-analysis.md)
- [Результаты GitHub Actions](reports/ci-static-analysis.md)
- [Исходные результаты](reports/before)
- [Дополнительный анализ тестов](reports/tests)

## Запуск

Нужны Python 3.12 и Java 17 или новее

В GitHub Actions используется Java 21

```text
python -m pip install -r requirements.txt
python scripts/run_checks.py
```

Скрипт запускает Black, Flake8, проверку сложности, Pyrefly, Vulture, Bandit и pytest по порядку

Результаты записываются в reports/static-analysis.md

## GitHub Actions

Workflow запускается после push и при pull_request

После запуска отчёт доступен в Summary и в artifact static-analysis-report

# PetStore API Tests

Короткий набор автотестов для публичного Swagger PetStore API v2 
(создание, получение, обновление и удаление питомцев).

## Требования
- Python 3.10+ (рекомендуется 3.13)
- pip
- Интернет-доступ

## Установка
- python -m venv .venv
- source .venv/bin/activate      # macOS/Linux
- .\.venv\Scripts\Activate.ps1 # Windows PowerShell
- pip install -r requirements.txt
# Все тесты с подробным выводом
pytest -v -s
# Генерация HTML-отчета
pytest -v --tb=short --html=test_report.html --self-contained-html -s
# Альтернатива: запуск через скрипт
python run_tests.py

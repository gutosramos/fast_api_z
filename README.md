poetry run ruff format .
poetry run ruff check . 
poetry run ruff check . --fix

---
poetry run pytest

poetry run pytest --cov=fastapi_zero -vv
poetry run coverage html


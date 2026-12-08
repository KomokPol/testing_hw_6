# Результаты проверок

Python: `3.12.16`

Система: `Linux-7.0.0-1020-azure-x86_64-with-glibc2.43`

Коммит: `a998792eb653db26448cdf6a30d52d6994a5f55d`

- black: `26.12.0`
- flake8: `7.5.0`
- flake8-cognitive-complexity: `0.1.0`
- pyrefly: `1.5.2`
- vulture: `2.16`
- bandit: `1.9.4`
- pytest: `8.1.1`

## 1. Black

Команда: `/opt/hostedtoolcache/Python/3.12.16/x64/bin/python -m black --check --diff src`

Код возврата: `0`

````text
All done! ✨ 🍰 ✨
11 files would be left unchanged.

````

## 2. Flake8

Команда: `/opt/hostedtoolcache/Python/3.12.16/x64/bin/python -m flake8 src --extend-ignore=CCR001`

Код возврата: `0`

````text
Вывод пустой

````

## 3. Cognitive complexity

Команда: `/opt/hostedtoolcache/Python/3.12.16/x64/bin/python -m flake8 src --select=CCR001 --max-cognitive-complexity=7`

Код возврата: `0`

````text
Вывод пустой

````

## 4. Pyrefly

Команда: `/opt/hostedtoolcache/Python/3.12.16/x64/bin/python -m pyrefly check`

Код возврата: `0`

````text
 INFO Checking project configured at `/home/runner/work/testing_hw_6/testing_hw_6/pyrefly.toml`
 INFO 0 errors

````

## 5. Vulture

Команда: `/opt/hostedtoolcache/Python/3.12.16/x64/bin/python -m vulture src vulture_whitelist.py`

Код возврата: `0`

````text
Вывод пустой

````

## 6. Bandit

Команда: `/opt/hostedtoolcache/Python/3.12.16/x64/bin/python -m bandit -r src`

Код возврата: `0`

````text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.16
Run started:2026-12-08 20:35:04.708809+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 688
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 3

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):

````

## 7. Pytest

Команда: `/opt/hostedtoolcache/Python/3.12.16/x64/bin/python -m pytest -q`

Код возврата: `0`

````text
.......................................................................  [100%]
71 passed in 6.78s

````

**Все обязательные проверки вернули код 0**

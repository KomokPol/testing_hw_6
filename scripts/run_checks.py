from importlib.metadata import version
import os
from pathlib import Path
import platform
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "reports" / "static-analysis.md"
CHECKS = [
    ("1. Black", ["black", "--check", "--diff", "src"]),
    ("2. Flake8", ["flake8", "src", "--extend-ignore=CCR001"]),
    (
        "3. Cognitive complexity",
        ["flake8", "src", "--select=CCR001", "--max-cognitive-complexity=7"],
    ),
    ("4. Pyrefly", ["pyrefly", "check"]),
    ("5. Vulture", ["vulture", "src", "vulture_whitelist.py"]),
    ("6. Bandit", ["bandit", "-r", "src"]),
    ("7. Pytest", ["pytest", "-q"]),
]


def append(text):
    with REPORT.open("a", encoding="utf-8") as report:
        report.write(text)


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("# Результаты проверок\n\n", encoding="utf-8")
    append(f"Python: `{platform.python_version()}`\n\n")
    append(f"Система: `{platform.platform()}`\n\n")
    append(f"Коммит: `{os.getenv('GITHUB_SHA', 'локальный запуск')}`\n\n")
    for package in (
        "black",
        "flake8",
        "flake8-cognitive-complexity",
        "pyrefly",
        "vulture",
        "bandit",
        "pytest",
    ):
        append(f"- {package}: `{version(package)}`\n")
    append("\n")
    environment = dict(os.environ, PYTHONIOENCODING="utf-8")
    for index, (title, arguments) in enumerate(CHECKS):
        command = [sys.executable, "-m", *arguments]
        append(f"## {title}\n\nКоманда: `{' '.join(command)}`\n\n")
        try:
            result = subprocess.run(
                command,
                cwd=ROOT,
                env=environment,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                encoding="utf-8",
                errors="replace",
                check=False,
            )
        except OSError as error:
            append(f"Не удалось запустить: `{error}`\n")
            return 127
        print(result.stdout, end="")
        append(f"Код возврата: `{result.returncode}`\n\n````text\n")
        append(result.stdout or "Вывод пустой\n")
        append("\n````\n\n")
        if result.returncode != 0:
            append("**Проверка не пройдена, следующие этапы не запускались**\n\n")
            for skipped_title, _ in CHECKS[index + 1 :]:
                append(f"- {skipped_title}\n")
            return result.returncode
    append("**Все обязательные проверки вернули код 0**\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

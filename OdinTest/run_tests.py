import os
import sys
import subprocess

TEST_FILE = "test_script.py"
REPORT_FILE = "report.html"

if __name__ == "__main__":
    # Удаляем старый отчёт, если есть
    if os.path.exists(REPORT_FILE):
        os.remove(REPORT_FILE)

    # Запускаем pytest с расширенной детализацией и выводом
    result = subprocess.run([
        sys.executable, "-m", "pytest",
        TEST_FILE,
        "--html=" + REPORT_FILE,
        "--self-contained-html",
        "-v",           # подробный вывод тестов
        "--tb=long"     # полный traceback для ошибок
    ])

    # Обработка результата
    if result.returncode == 0:
        print("Все тесты прошли успешно.")
    else:
        print("Некоторые тесты не прошли или возникли ошибки.")

    # Проверяем наличие отчёта
    if os.path.exists(REPORT_FILE):
        print(f"Файл отчёта '{REPORT_FILE}' успешно создан.")
    else:
        print(f"Файл отчёта '{REPORT_FILE}' не найден.")

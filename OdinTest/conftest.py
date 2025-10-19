# conftest.py
def pytest_runtest_makereport(item, call):
    if call.when == 'call':
        # Получить результат выполнения теста
        result = call.excinfo
        # Получить описание из документации тестовой функции
        description = item.function.__doc__
        if description:
            status = "PASSED" if result is None else "FAILED"
            print(f"\n{item.name} {status} — {description}")

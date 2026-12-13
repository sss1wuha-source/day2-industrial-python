from pathlib import Path

import decorators
from decorators import retry, square
from log_reader import iter_matching_lines

LOG = Path(__file__).parent / "app.log"

print("=== Эксперимент 1: маркер WARNING ===")
for number, text in iter_matching_lines(LOG, marker="WARNING"):
    print(f"{number}: {text}")

print()
print("=== Эксперимент 2: attempts=1 (повторов нет) ===")
calls = 0


@retry(attempts=1)
def always_fails() -> None:
    global calls
    calls += 1
    raise TimeoutError("ошибка")


try:
    always_fails()
except TimeoutError:
    print(f"Вызовов функции: {calls} (повторов не было)")

print()
print("=== Эксперимент 3: lru_cache со списком ===")
try:
    square([1, 2])
except TypeError as error:
    print(f"TypeError: {error}")

print()
print("=== Эксперимент 4: почему генератор, а не read().splitlines() ===")
print("read().splitlines() загружает весь файл в память: для лога на гигабайты")
print("это MemoryError. Генератор держит в памяти одну строку за раз, начинает")
print("выдавать результат сразу и позволяет остановиться раньше (islice).")

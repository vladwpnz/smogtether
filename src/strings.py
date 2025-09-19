"""
Функції для роботи з рядками + валідація типів.
"""
from typing import List, Optional

def _ensure_str(value) -> bool:
    if not isinstance(value, str):
        print(f"Помилка: очікувався рядок (str), отримано {type(value).__name__}")
        return False
    return True

def print_line(s: str) -> None:
    if not _ensure_str(s):
        return
    print(s)

def case_info(s: str) -> Optional[str]:
    if not _ensure_str(s):
        return None
    letters = [ch for ch in s if ch.isalpha()]
    if not letters:
        return "немає літер"
    if all(ch.isupper() for ch in letters):
        return "усі великі"
    if all(ch.islower() for ch in letters):
        return "усі малі"
    return "змішані"

def smogtether_upper_list() -> List[str]:
    return [ch.upper() for ch in "smogtether"]

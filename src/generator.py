"""
генератор, який поперемінно повертає слова «Парне» і «Непарне».
.
"""
from typing import Iterator

def parity_words() -> Iterator[str]:
    even = True
    while True:
        yield "Парне" if even else "Непарне"
        even = not even

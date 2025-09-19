import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.generator import parity_words

def test_parity_sequence():
    g = parity_words()
    assert [next(g) for _ in range(6)] == [
        "Парне","Непарне","Парне","Непарне","Парне","Непарне"
    ]

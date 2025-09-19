import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import io, sys
from src.strings import print_line, case_info, smogtether_upper_list

def _capture(fn, *a, **kw):
    buf, old = io.StringIO(), sys.stdout
    sys.stdout = buf
    try: fn(*a, **kw)
    finally: sys.stdout = old
    return buf.getvalue()

def test_print_line_ok():
    out = _capture(print_line, "hello")
    assert out.strip() == "hello"

def test_print_line_type_error():
    out = _capture(print_line, 123)
    assert "Помилка" in out

def test_case_info_variants():
    assert case_info("ABC") == "усі великі"
    assert case_info("abc") == "усі малі"
    assert case_info("AbC") == "змішані"
    assert case_info("123!!!") == "немає літер"
    assert case_info(123) is None

def test_smogtether_upper_list():
    assert "".join(smogtether_upper_list()) == "SMOGTETHER"

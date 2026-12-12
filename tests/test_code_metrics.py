from utils.code_metrics import FEATURES, extract_metrics
from tests.conftest import SAMPLE_CODE


def test_extract_returns_all_features():
    m = extract_metrics(SAMPLE_CODE)
    assert set(FEATURES) <= set(m)
    assert m["n_functions"] == 2 and m["n_classes"] == 1


def test_cyclomatic_complexity_counts_branches():
    m = extract_metrics(SAMPLE_CODE)
    assert m["cc_max"] == 2  # div(): 1 + 1 branche


def test_invalid_or_empty_code_returns_none():
    assert extract_metrics("def broken(:") is None
    assert extract_metrics("   ") is None

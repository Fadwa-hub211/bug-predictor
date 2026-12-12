import numpy as np

from core.dataset import generate as generate_dataset
from utils import preprocessing
from utils.preprocessing import Winsorizer
from utils.code_metrics import FEATURES


def test_clean_removes_duplicates_and_keeps_binary_target():
    df, report = preprocessing.clean(generate_dataset(300), FEATURES)
    assert report["duplicates_removed"] > 0
    assert set(df["defects"].unique()) <= {0, 1}


def test_split_is_stratified():
    df, _ = preprocessing.clean(generate_dataset(500), FEATURES)
    _, _, y_train, y_test = preprocessing.split(df, FEATURES)
    assert abs(y_train.mean() - y_test.mean()) < 0.03


def test_winsorizer_clips_outliers():
    X = np.arange(100, dtype=float).reshape(-1, 1)
    X[-1] = 10_000
    out = Winsorizer().fit(X).transform(X)
    assert out.max() < 10_000

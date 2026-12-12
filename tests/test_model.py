import pytest

from core.dataset import CsvLoader, LoaderFactory, SyntheticLoader
from core.model import ModelFactory
from pipeline.predictor import Predictor
from utils.metrics import risk_level
from tests.conftest import SAMPLE_CODE


def test_factory_builds_every_model():
    for name in ModelFactory.available():
        assert hasattr(ModelFactory.create(name), "fit")
    with pytest.raises(ValueError):
        ModelFactory.create("inconnu")


def test_loader_factory():
    assert isinstance(LoaderFactory.create("synthetic"), SyntheticLoader)
    assert isinstance(LoaderFactory.create("data.csv"), CsvLoader)
    with pytest.raises(FileNotFoundError):
        CsvLoader("n_existe_pas.csv").load()


def test_predictor_is_singleton(model_path):
    Predictor.reset()
    assert Predictor.instance(model_path) is Predictor.instance(model_path)


def test_prediction_is_probability(model_path):
    Predictor.reset()
    res = Predictor.instance(model_path).predict_code(SAMPLE_CODE)
    assert 0 <= res["probability"] <= 1
    assert res["risk"] in {"faible", "moyen", "élevé"}


def test_risk_levels():
    assert risk_level(0.1) == "faible" and risk_level(0.5) == "moyen" and risk_level(0.9) == "élevé"


def test_big_complex_file_is_riskier_than_tiny_one(model_path):
    Predictor.reset()
    p = Predictor.instance(model_path)
    big = "\n".join(f"def f{i}(x):\n" + "".join(f"    if x == {j}:\n        x += {j}\n" for j in range(25)) + "    return x\n"
                    for i in range(40))
    assert p.predict_code(big)["probability"] > p.predict_code("x = 1\n")["probability"]

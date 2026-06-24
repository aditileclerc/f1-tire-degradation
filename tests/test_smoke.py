from f1deg.data.load import load_season


def test_import():
    assert callable(load_season)

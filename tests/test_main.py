from app.main import fill_rate


def test_fill_rate_normal():
    assert fill_rate(7, 13) == 0.35


def test_fill_rate_station_vide():
    assert fill_rate(0, 0) == 0.0

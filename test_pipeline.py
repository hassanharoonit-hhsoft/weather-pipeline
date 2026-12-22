from pipeline import transform


def test_transform_drops_missing_values():
    raw = {"time": ["2026-01-01T00:00", "2026-01-01T01:00"],
           "temperature_2m": [10.5, None],
           "relative_humidity_2m": [60, 61]}
    assert transform(raw) == [("2026-01-01T00:00", 10.5, 60)]

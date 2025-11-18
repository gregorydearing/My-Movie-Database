# tests/test_stats.py
from movies_db import show_stats, movies

def test_stats_computation(monkeypatch, capsys):
    # temporarily set movies to a known dict
    original = movies.copy()
    try:
        movies.clear()
        movies.update({"A": 5.0, "B": 7.0, "C": 9.0})
        show_stats()
        captured = capsys.readouterr()
        assert "Average rating: 7.00" in captured.out
        assert "Median rating: 7.00" in captured.out
    finally:
        movies.clear()
        movies.update(original)
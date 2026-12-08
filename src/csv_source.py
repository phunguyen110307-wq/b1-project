import csv
from src.sources import PriceSource

def to_float(value):
    if value == "":
        return None
    return float(value)

def to_int(value):
    if value == "":
        return None
    return int(value)

class CsvSource(PriceSource):
    def load(self, symbol):
        path = f"data/{symbol}.csv"
        rows = []
        with open(path, newline="", encoding="utf-8") as f:
            for raw in csv.DictReader(f):
                rows.append({
                    "date": raw["date"],
                    "open": to_float(raw["open"]),
                    "high": to_float(raw["high"]),
                    "low": to_float(raw["low"]),
                    "close": to_float(raw["close"]),
                    "volume": to_int(raw["volume"]),
                })
        return rows





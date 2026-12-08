from abc import ABC, abstractmethod

class PriceSource(ABC):
    @abstractmethod
    def load(self, symbol: str) -> list[dict]:
        """Trả về danh sách dòng với các cột: date, close."""
        ...

class FakeSource(PriceSource):
    def load(self, symbol):
        return [{"date": "2026-01-01", "close": 100}]

if __name__ == "__main__":
    print(FakeSource().load("VNM"))


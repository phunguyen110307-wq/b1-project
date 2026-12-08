import os
from mathutil.returns import daily_return
from src.csv_source import CsvSource
from src.quality import kiem_tra_dong
from src.quality import kiem_tra_dong, loc_dong_hop_le

def main():
    kind = os.getenv("PRICE_SOURCE", "csv")
    if kind not in ("csv", "vnstock"):
        raise ValueError(f"PRICE_SOURCE không hợp lệ: {kind!r}")
    print("Nguồn:", kind)
    print(daily_return(100, 110))

    rows = CsvSource().load("VNM")
    print("Số dòng:", len(rows))
    print(rows[0])
    print(kiem_tra_dong({"open": 100, "high": 105, "low": 99, "close": 104}))  # True
    print(kiem_tra_dong({"open": 100, "high": 105, "low": 99, "close": 0}))  # False
    hop_le, bi_loai = loc_dong_hop_le(rows)
    print("Hợp lệ:", len(hop_le))
    print("Bị loại:", bi_loai)

if __name__ == "__main__":
    main()
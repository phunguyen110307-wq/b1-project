def kiem_tra_dong(row):
    for col in ("open", "high", "low", "close"):
        if row[col] is None:
            return False
    if row["close"] <= 0:
        return False
    if row["high"] < row["low"]:
        return False
    for col in ("open", "high", "low", "close"):
        if row[col] <= 0:
            return False
    return True

def loc_dong_hop_le(rows):
    hop_le = []
    bi_loai = 0
    for row in rows:
        if kiem_tra_dong(row):
            hop_le.append(row)   # dòng hợp lệ: thêm vào danh sách
        else:
            bi_loai += 1         # dòng xấu: đếm lại
    return hop_le, bi_loai


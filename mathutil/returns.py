def daily_return(prev_close, close):
    if prev_close is None or prev_close == 0:
        return None
    return (close - prev_close) / prev_close

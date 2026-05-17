import yfinance as yf


def load_stock_data(ticker, start_date, end_date):

    df = yf.download(ticker, start=start_date, end=end_date)

    if df is None or df.empty:
        raise ValueError(f"No data found for ticker: {ticker}")

    df.reset_index(inplace=True)

    df = df[["Date", "Close"]]

    df.dropna(inplace=True)

    return df
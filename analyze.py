import yfinance as yf

tickers = ["AAPL", "TSLA", "NVDA"]

for symbol in tickers:
    stock = yf.Ticker(symbol)
    hist = stock.history(period="5d")
    latest = hist["Close"].iloc[-1]
    avg = hist["Close"].mean()
    signal = "BUY" if latest < avg else "HOLD"
    print(f"{symbol}: ${latest:.2f} | 5d avg: ${avg:.2f} | Signal: {signal}")

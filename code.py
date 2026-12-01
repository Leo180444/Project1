import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import yfinance as yf
import statsmodels

print("pandas", pd.__version__)
print("numpy", np.__version__)
print("Alles importiert.")


# ETF auf den MSCI World als erstes Beispiel
df = yf.download("URTH", start="2015-01-01", auto_adjust=True)

print(df.tail())

df["Close"].plot(title="URTH Schlusskurs")
plt.show()
close = df["Close"].squeeze()
returns = close.pct_change().dropna()

print("Mittlere Tagesrendite:", returns.mean())
print("Annualisierte Vola:", returns.std() * (252 ** 0.5))

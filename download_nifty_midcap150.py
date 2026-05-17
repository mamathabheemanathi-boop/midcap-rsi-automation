import yfinance as yf
import pandas as pd
import os
from datetime import datetime
import gspread
from oauth2client.service_account import ServiceAccountCredentials
import json

# ==============================
# GOOGLE SHEETS AUTH
# ==============================

scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

creds_dict = json.loads(os.environ['GOOGLE_SERVICE_ACCOUNT'])

creds = ServiceAccountCredentials.from_json_keyfile_dict(creds_dict, scope)
client = gspread.authorize(creds)

sheet = client.open("Nifty Midcap 150 RSI").sheet1

# Clear old data
sheet.clear()

# ==============================
# STOCK LIST
# ==============================

stocks = [
    "ABBOTINDIA.NS","ABCAPITAL.NS","ABFRL.NS","AEGISLOG.NS",
    "ALKEM.NS","APLAPOLLO.NS","APOLLOTYRE.NS","ASHOKLEY.NS",
    "ASTRAL.NS","AUROPHARMA.NS","BALKRISIND.NS","BANKBARODA.NS",
    "BEL.NS","BHARATFORG.NS","BHEL.NS","BIOCON.NS",
    "CANBK.NS","COFORGE.NS","COLPAL.NS","CONCOR.NS",
    "CROMPTON.NS","DALBHARAT.NS","DEEPAKNTR.NS","ESCORTS.NS",
    "EXIDEIND.NS","FEDERALBNK.NS","GLENMARK.NS","GMRINFRA.NS",
    "HINDPETRO.NS","IDFCFIRSTB.NS","INDHOTEL.NS","INDUSTOWER.NS",
    "IRCTC.NS","JINDALSTEL.NS","JSWENERGY.NS","LICHSGFIN.NS",
    "LUPIN.NS","MRF.NS","MUTHOOTFIN.NS","NAUKRI.NS",
    "NMDC.NS","OBEROIRLTY.NS","OIL.NS","PAGEIND.NS",
    "PETRONET.NS","PIDILITIND.NS","PNB.NS","POLYCAB.NS",
    "RECLTD.NS","SAIL.NS","SHREECEM.NS","SRF.NS",
    "SUNTV.NS","TATACOMM.NS","TORNTPHARM.NS","TRENT.NS",
    "TVSMOTOR.NS","UBL.NS","UNIONBANK.NS","UPL.NS",
    "VEDL.NS","VOLTAS.NS","ZEEL.NS"
]

# ==============================
# RSI FUNCTION
# ==============================

def calculate_rsi(data, period=14):
    delta = data.diff()

    gain = delta.where(delta > 0, 0)
    loss = -delta.where(delta < 0, 0)

    avg_gain = gain.rolling(window=period).mean()
    avg_loss = loss.rolling(window=period).mean()

    rs = avg_gain / avg_loss

    rsi = 100 - (100 / (1 + rs))

    return rsi

# ==============================
# DOWNLOAD & CALCULATE
# ==============================

results = []

for stock in stocks:

    try:
        df = yf.download(stock, period="6mo", interval="1d", progress=False)

        if df.empty:
            print(f"{stock} -> No data")
            continue

        close = df['Close']

        rsi22 = round(calculate_rsi(close, 22).iloc[-1], 2)
        rsi44 = round(calculate_rsi(close, 44).iloc[-1], 2)
        rsi66 = round(calculate_rsi(close, 66).iloc[-1], 2)

        current_price = round(close.iloc[-1], 2)

        results.append([
            stock.replace(".NS",""),
            current_price,
            rsi22,
            rsi44,
            rsi66,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ])

        print(f"{stock} -> Success")

    except Exception as e:
        print(f"{stock} -> Failed : {e}")

# ==============================
# SAVE TO GOOGLE SHEET
# ==============================

headers = [
    "NSE Symbol",
    "Current Price",
    "RSI 22",
    "RSI 44",
    "RSI 66",
    "Updated Time"
]

sheet.append_row(headers)

for row in results:
    sheet.append_row(row)

print("Google Sheet Updated Successfully")

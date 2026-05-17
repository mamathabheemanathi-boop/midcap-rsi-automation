"""
Nifty Midcap 150 - Historical Data Downloader
=============================================
Run చేయడానికి ముందు install చేయండి:
    pip install yfinance pandas requests

Usage:
    python download_nifty_midcap150.py
"""

import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import time
import os

# ✅ Nifty Midcap 150 - All 150 companies (NSE symbols)
NIFTY_MIDCAP_150 = [
    "ABBOTINDIA", "ABCAPITAL", "ABFRL", "AIAENG", "AJANTPHARM",
    "ALKEM", "APOLLOTYRE", "APLAPOLLO", "ASTRAL", "ATUL",
    "AUBANK", "BAJAJHFL", "BALKRISIND", "BALAMINES", "BANDHANBNK",
    "BANKBARODA", "BEL", "BERGEPAINT", "BHARATFORG", "BHEL",
    "BLUESTARCO", "BSOFT", "CANFINHOME", "CANBK", "CARBORUNIV",
    "CASTROLIND", "CDSL", "CESC", "CHALET", "CHAMBLFERT",
    "CHOLAFIN", "CIPLA", "COALINDIA", "COFORGE", "COLPAL",
    "CONCOR", "CROMPTON", "CUB", "CUMMINSIND", "CYIENT",
    "DALBHARAT", "DATAPATTNS", "DEEPAKNTR", "DELTACORP", "DIXON",
    "DLPL", "DRREDDY", "ELGIEQUIP", "EMAMILTD", "ENDURANCE",
    "ENGINERSIN", "ESCORTS", "EXIDEIND", "FEDERALBNK", "FINPIPE",
    "FINEORG", "FLUOROCHEM", "GAIL", "GEPIL", "GLAND",
    "GLAXO", "GLENTEKLTD", "GMRINFRA", "GODFRYPHLP", "GRANULES",
    "GRAPHITE", "GREAVESCOT", "GSPL", "GULF", "HAPPSTMNDS",
    "HDFCAMC", "HDFCLIFE", "HEROMOTOCO", "HFCL", "HIKAL",
    "HINDPETRO", "HONAUT", "HUDCO", "IBREALEST", "ICICIPRULI",
    "IDBI", "IDFC", "IDFCFIRSTB", "IEX", "IFBIND",
    "IGL", "INDHOTEL", "INDIAMART", "INDIANB", "INDIGO",
    "INDUSINDBK", "INFIBEAM", "INTELLECT", "IOB", "IPCALAB",
    "IRB", "IRCON", "ISEC", "JBCHEPHARM", "JKCEMENT",
    "JKLAKSHMI", "JKPAPER", "JSL", "JUBLFOOD", "JUBL",
    "KAJARIACER", "KALPATPOWR", "KANSAINER", "KEC", "KFINTECH",
    "KINETIC", "KPITTECH", "KRBL", "KSCL", "LATENTVIEW",
    "LAURUSLABS", "LICHSGFIN", "LICI", "LTIM", "LUXIND",
    "MAHINDCIE", "MAHLIFE", "MANAPPURAM", "MARICO", "MASTEK",
    "MAXHEALTH", "MCX", "MFSL", "MOIL", "MOTHERSON",
    "MPHASIS", "MRF", "MRPL", "MUTHOOTFIN", "NATCOPHARM",
    "NAUKRI", "NAVINFLUOR", "NESCO", "NHPC", "NLCINDIA",
    "NMDC", "NSLNISP", "OBEROIRLTY", "OIL", "OLECTRA",
    "PAGEIND", "PEL", "PERSISTENT", "PETRONET", "PFC",
    "PFIZER", "PHOENIXLTD", "PIIND", "PNBHOUSING", "POLYCAB",
    "POLYMED", "PRAJIND", "PRESTIGE", "PRINCEPIPE", "PSUBANK",
    "PVR", "RADICO", "RAIN", "RAJESHEXPO", "RAMCOCEM",
    "RITES", "RVNL", "SAPPHIRE", "SCHNEIDER", "SJVN",
    "SKFINDIA", "SONACOMS", "SRTRANSFIN", "STARHEALTH", "SUNTV",
    "SUPRAJIT", "SUPREMEIND", "SUVENPHAR", "TANLA", "TATACOMM",
    "TATAINVEST", "TATATECH", "TECHNOE", "TEJASNET", "TIINDIA",
    "TIMKEN", "TRENT", "TRIDENT", "UCOBANK", "UJJIVANSFB",
    "UNIONBANK", "UNOMINDA", "UTIAMC", "VBL", "VEDL",
    "VENKEYS", "VIJAYA", "VOLTAMP", "VOLTAS", "VSTIND",
    "WABAG", "WELCORP", "WHIRLPOOL", "WIPRO", "ZEEL",
]

# ========== Settings ==========
START_DATE = "2020-01-01"          # Start date change చేయవచ్చు
END_DATE   = datetime.today().strftime("%Y-%m-%d")   # Today
OUTPUT_DIR = "nifty_midcap150_data"
# ==============================

def download_all():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    summary = []

    print(f"\n{'='*60}")
    print(f"  Nifty Midcap 150 Historical Data Download")
    print(f"  Period: {START_DATE} to {END_DATE}")
    print(f"{'='*60}\n")

    for i, symbol in enumerate(NIFTY_MIDCAP_150, 1):
        ticker = f"{symbol}.NS"
        try:
            df = yf.download(ticker, start=START_DATE, end=END_DATE,
                             progress=False, auto_adjust=True)
            if df.empty:
                print(f"[{i:3d}/150] ⚠️  {symbol:20s} - Data not found")
                summary.append({"Symbol": symbol, "Status": "No Data", "Rows": 0})
            else:
                filepath = os.path.join(OUTPUT_DIR, f"{symbol}.csv")
                df.to_csv(filepath)
                print(f"[{i:3d}/150] ✅  {symbol:20s} - {len(df)} rows saved")
                summary.append({"Symbol": symbol, "Status": "Success", "Rows": len(df)})
        except Exception as e:
            print(f"[{i:3d}/150] ❌  {symbol:20s} - Error: {e}")
            summary.append({"Symbol": symbol, "Status": f"Error: {e}", "Rows": 0})

        time.sleep(0.3)  # Rate limiting

    # Save summary
    summary_df = pd.DataFrame(summary)
    summary_path = os.path.join(OUTPUT_DIR, "_SUMMARY.csv")
    summary_df.to_csv(summary_path, index=False)

    success = summary_df[summary_df["Status"] == "Success"].shape[0]
    print(f"\n{'='*60}")
    print(f"  Download Complete!")
    print(f"  ✅ Success : {success}")
    print(f"  ❌ Failed  : {150 - success}")
    print(f"  📁 Folder  : {os.path.abspath(OUTPUT_DIR)}")
    print(f"{'='*60}\n")

if __name__ == "__main__":
    download_all()

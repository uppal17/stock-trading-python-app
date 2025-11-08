import requests
import csv
import os 
from dotenv import load_dotenv
load_dotenv()

POLYGON_API_KEY = os.getenv("POLYGON_API_KEY")
#print(API_KEY)
#print("hello world")


url = f"https://api.massive.com/v3/reference/tickers?market=stocks&active=true&order=asc&limit=1000&sort=ticker&apiKey={POLYGON_API_KEY}"

response = requests.get(url)
tickers = []
data = response.json()
for ticker in data['results']:
    tickers.append(ticker)

#while 'next_url' in data:
while len(tickers) < 5000:
    print('requesting next page', data['next_url'])
    response = requests.get(data['next_url'] + f'&apiKey={POLYGON_API_KEY}')
    data = response.json()
    print(data)
    for ticker in data['results']:
        tickers.append(ticker)

example_ticker =  {'ticker': 'HON',
 'name': 'Honeywell International, Inc.',
 'market': 'stocks',
 'locale': 'us',
 'primary_exchange': 'XNAS',
 'type': 'CS',
 'active': True,
 'currency_name': 'usd',
 'cik': '0000773840',
 'composite_figi': 'BBG000H556T9',
 'share_class_figi': 'BBG001S5X1N1',
 'last_updated_utc': '2025-11-07T07:06:06.770555462Z'}

fieldnames = list(example_ticker.keys())
output_csv = 'tickers.csv'
with open(output_csv, mode = 'w',newline='',encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    for t in tickers:
        row = {key: t.get(key, '') for key in fieldnames}
        writer.writerow(row)
print(f'Wrote {len(tickers)} rows to {output_csv}')
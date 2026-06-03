"""Run this once to convert the Excel file to JSON for the Flask app."""
import pandas as pd
import json

df = pd.read_excel('Final_Data_2030_Tagging_Updated.xlsx')
df.columns = df.columns.str.strip()
df = df.fillna('')
records = df.to_dict(orient='records')

with open('assets_data.json', 'w') as f:
    json.dump(records, f)

print(f"✓ Saved {len(records)} asset records to assets_data.json")
